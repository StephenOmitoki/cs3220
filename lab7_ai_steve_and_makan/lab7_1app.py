# lab7_1app.py
import streamlit as st
import lab7_1 as lab


def main():
    st.title("Lab 7.1 — Dinner accommodation")
    st.write("Seat five people in six chairs. B cannot sit beside A, C or E.")

    csp = lab.CSP()

    with st.expander("Constraint graph and AC-3"):
        graph = lab.make_graph(csp)
        st.iframe(graph.generate_html(), height=320)
        st.caption("Every edge requires different chairs. Red edges also forbid adjacent chairs.")

        after = lab.ac3(csp)
        rows = []

        for person in csp.variables:
            rows.append({
                "Person": person,
                "Before": str(csp.domains[person]),
                "After": str(after[person])
            })

        st.table(rows)

    traces = {}
    results = []

    for method in lab.METHODS:
        solved, seating, count, steps = lab.solve_dinner(method)
        traces[method] = steps
        results.append({"Method": method, "Placements": count})

    st.table(results)

    method = st.selectbox("Choose a search to replay", lab.METHODS)
    steps = traces[method]
    step = st.slider("Assignment step", 0, len(steps) - 1, 0, key=method)

    message, assignment = steps[step]
    st.write(message)

    seats = ["", "1: empty", "2: empty", "3: empty",
             "4: empty", "5: empty", "6: empty"]

    for person in assignment:
        chair = assignment[person]
        seats[chair] = f"{chair}: {person}"

    # Read the chairs clockwise from the top.
    st.table([
        ["",       seats[1], ""],
        [seats[6], "Table",  seats[2]],
        [seats[5], "Table",  seats[3]],
        ["",       seats[4], ""]
    ], hide_header=True, hide_index=True)


if __name__ == "__main__":
    main()