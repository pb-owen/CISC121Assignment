
import gradio as gr
import random
import time
import os
from html import escape


# Default example dataset
DEFAULT_DATA = """Stauffer Library, 32
West Campus, 24
Queen's Centre, 45
Kingston Hall, 10
University Avenue, 18"""


# -----------------------------------------
# MERGE SORT ALGORITHM
# -----------------------------------------

def merge_sort(stops, steps=None):

    if steps is None:
        steps = []

    # Base case
    if len(stops) <= 1:
        return stops

    # Divide the list into two halves
    middle = len(stops) // 2
    left = stops[:middle]
    right = stops[middle:]

    steps.append((
        f"Splitting into groups of {len(left)} and {len(right)}",
        stops.copy(),
        [],
        "split"
    ))

    # Recursively sort both halves
    left = merge_sort(left, steps)
    right = merge_sort(right, steps)

    # Merge the sorted halves
    return merge(left, right, steps)


def merge(left, right, steps):

    result = []
    i = 0
    j = 0

    # Compare the crowd counts of both groups
    while i < len(left) and j < len(right):

        steps.append((
            f"Comparing {left[i][0]} ({left[i][1]}) "
            f"with {right[j][0]} ({right[j][1]})",
            result + left[i:] + right[j:],
            [left[i][0], right[j][0]],
            "compare"
        ))

        # Larger crowd counts receive higher priority
        if left[i][1] >= right[j][1]:
            selected = left[i]
            result.append(selected)
            i += 1
        else:
            selected = right[j]
            result.append(selected)
            j += 1

        steps.append((
            f"Selected {selected[0]}: {selected[1]} people",
            result + left[i:] + right[j:],
            [selected[0]],
            "merge"
        ))

    # Append remaining elements
    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    steps.append((
        "Merge completed for this group",
        result.copy(),
        [],
        "merge"
    ))

    return result


# -----------------------------------------
# INPUT VALIDATION
# -----------------------------------------

def parse_input(text):

    stops = []
    names = set()

    for line_number, line in enumerate(
        text.splitlines(), start=1
    ):

        if not line.strip():
            continue

        parts = line.split(",")

        if len(parts) != 2:
            raise ValueError(
                f"Line {line_number}: use Stop Name, Crowd Count."
            )

        name = parts[0].strip()
        count_text = parts[1].strip()

        if not name:
            raise ValueError(
                f"Line {line_number}: stop name cannot be empty."
            )

        if name.lower() in names:
            raise ValueError(
                f"Duplicate shuttle stop: {name}."
            )

        try:
            count = int(count_text)
        except ValueError:
            raise ValueError(
                f"Line {line_number}: crowd count must be a whole number."
            )

        if count < 0:
            raise ValueError(
                f"Line {line_number}: crowd count cannot be negative."
            )

        if count > 10000:
            raise ValueError(
                f"Line {line_number}: crowd count cannot exceed 10,000."
            )

        stops.append((name, count))
        names.add(name.lower())

    if not stops:
        raise ValueError("Enter at least one shuttle stop.")

    if len(stops) > 20:
        raise ValueError("Enter a maximum of 20 shuttle stops.")

    return stops


# -----------------------------------------
# VISUALIZATION
# -----------------------------------------

def create_chart(stops, highlighted=None, stage="initial",
                 scale=None):

    if highlighted is None:
        highlighted = []

    if not stops:
        return "<p>No shuttle stops to display.</p>"

    maximum = scale or max(
        1, max(stop[1] for stop in stops)
    )

    html = """
    <div style="padding:18px; border-radius:12px;
                border:1px solid #94a3b8;">
    """

    for name, count in stops:

        width = (count / maximum) * 100
        color = "#5489C7"

        # Orange highlights the values being compared
        if stage == "compare" and name in highlighted:
            color = "#E9A23B"

        # Green highlights a selected value
        elif stage == "merge" and name in highlighted:
            color = "#26966C"

        # Purple indicates a group being split
        elif stage == "split":
            color = "#9370DB"

        # Green indicates the completed ranking
        elif stage == "finished":
            color = "#26966C"

        safe_name = escape(name)

        html += f"""
        <div style="margin-bottom:16px;">
            <div style="display:flex;
                        justify-content:space-between;
                        margin-bottom:5px;">
                <strong>{safe_name}</strong>
                <span>{count} people</span>
            </div>

            <div style="background:#dbe3ed;
                        height:25px;
                        border-radius:5px;">
                <div style="background:{color};
                            width:{width}%;
                            height:25px;
                            border-radius:5px;">
                </div>
            </div>
        </div>
        """

    html += "</div>"

    return html


# -----------------------------------------
# APPLICATION FUNCTIONS
# -----------------------------------------

def generate_data():

    names = [
        "Stauffer Library",
        "West Campus",
        "Queen's Centre",
        "Kingston Hall",
        "University Avenue"
    ]

    records = []

    for name in names:
        count = random.randint(0, 80)
        records.append(f"{name}, {count}")

    return "\n".join(records)


def run_simulation(text, delay):

    # Validate the user's input
    try:
        stops = parse_input(text)

    except ValueError as error:
        yield "", f"Input error: {error}", [], ""
        return

    steps = []

    # Use a fixed scale throughout the animation
    scale = max(1, max(stop[1] for stop in stops))

    # Record the initial dataset
    yield (
        create_chart(stops, scale=scale),
        "Starting Merge Sort with the original dataset.",
        [],
        ""
    )

    time.sleep(delay)

    # Execute our Merge Sort algorithm
    ranked_stops = merge_sort(stops, steps)

    # Animate every recorded step
    for index, step in enumerate(steps, start=1):

        message, current, highlighted, stage = step

        yield (
            create_chart(
                current, highlighted, stage, scale
            ),
            f"Step {index}/{len(steps)}: {message}",
            [],
            ""
        )

        time.sleep(delay)

    # Create the final ranking table
    table = []

    for rank, stop in enumerate(ranked_stops, start=1):

        table.append([
            rank,
            stop[0],
            stop[1]
        ])

    highest_stop = ranked_stops[0]

    # Generate a transportation recommendation
    if highest_stop[1] == 0:

        recommendation = (
            "No passengers are currently waiting. "
            "An additional shuttle is not needed."
        )

    else:

        tied_stops = []

        for name, count in ranked_stops:
            if count == highest_stop[1]:
                tied_stops.append(name)

        recommendation = (
            f"Send an additional shuttle to "
            f"{highest_stop[0]}, where "
            f"{highest_stop[1]} people are waiting."
        )

        if len(tied_stops) > 1:
            recommendation += (
                "\nEqual highest crowd counts: "
                + ", ".join(tied_stops)
                + ". Original input order breaks the tie."
            )

    # Display the completed results
    yield (
        create_chart(
            ranked_stops, stage="finished", scale=scale
        ),
        "Merge Sort completed successfully!",
        table,
        recommendation
    )


# -----------------------------------------
# GRADIO USER INTERFACE
# -----------------------------------------

def build_app():

    with gr.Blocks(
        title="Campus Shuttle Crowd Ranker"
    ) as app:

        gr.Markdown("""
        # Campus Shuttle Crowd Ranker

        ### An Interactive Merge Sort Simulation

        Rank campus shuttle stops from the most crowded
        to the least crowded and determine where an
        additional shuttle should be sent.
        """)

        with gr.Row():

            with gr.Column():

                shuttle_input = gr.Textbox(
                    label="Shuttle Stop Data",
                    value=DEFAULT_DATA,
                    lines=9,
                    info="Enter one stop per line: Stop Name, Crowd Count"
                )

                with gr.Row():

                    random_button = gr.Button(
                        "Generate Random Data"
                    )

                    reset_button = gr.Button(
                        "Reset Example"
                    )

                speed = gr.Slider(
                    minimum=0.1,
                    maximum=1.0,
                    value=0.3,
                    step=0.1,
                    label="Animation Delay (seconds)"
                )

                sort_button = gr.Button(
                    "Run Merge Sort",
                    variant="primary"
                )

                gr.Markdown("""
                ### Colour Legend

                - Blue: Original or unhighlighted values
                - Purple: Splitting a group
                - Orange: Comparing two crowd counts
                - Green: Selected value or completed ranking
                """)

            with gr.Column():

                visualization = gr.HTML(
                    value=create_chart(
                        parse_input(DEFAULT_DATA)
                    ),
                    label="Merge Sort Visualization"
                )

                status = gr.Textbox(
                    label="Current Algorithm Step",
                    interactive=False
                )

        ranking = gr.Dataframe(
            headers=[
                "Rank",
                "Shuttle Stop",
                "Crowd Count"
            ],
            datatype=["number", "str", "number"],
            interactive=False,
            label="Final Shuttle Stop Ranking"
        )

        recommendation = gr.Textbox(
            label="Shuttle Allocation Recommendation",
            interactive=False,
            lines=3
        )

        gr.Markdown("""
        ### How Merge Sort Works

        1. Divide the list into smaller groups.
        2. Recursively sort each group.
        3. Compare crowd counts and merge the groups.
        4. Return the final ranking in descending order.

        **Time Complexity:** O(n log n)

        **Auxiliary Space Complexity:** O(n) for the
        sorting algorithm, excluding animation records.

        **Sorting Method:** Stable Merge Sort
        """)

        random_button.click(
            fn=generate_data,
            inputs=[],
            outputs=shuttle_input
        )

        reset_button.click(
            fn=lambda: DEFAULT_DATA,
            inputs=[],
            outputs=shuttle_input
        )

        sort_button.click(
            fn=run_simulation,
            inputs=[shuttle_input, speed],
            outputs=[
                visualization,
                status,
                ranking,
                recommendation
            ]
        )

    return app


# Launch the application
if __name__ == "__main__":

    app = build_app()

    app.queue().launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860))
    )
