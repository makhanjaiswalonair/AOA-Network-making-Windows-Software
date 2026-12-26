# AOA Project Manager

Plan construction activities, draw an activity-on-arrow network and see which delays affect completion.

**[Download the offline browser planner](https://github.com/makhanjaiswalonair/AOA-Network-making-Windows-Software/releases/download/planner-v1.0.0/planner.html)** and open the saved HTML file in Edge. No account, installer or internet connection is needed after download. You can also open planner.html directly from a checkout.

![Foundation project showing the network and float table](preview.png)

## Try two schedules

- **Foundation works** takes eight working days. Change steel preparation from two to five days. Its three days of float disappear, but completion stays at day eight. A sixth day delays the pour.
- **Interior fit-out** takes nine working days. Wiring and plumbing both control inspection. Speeding up just one will leave the completion date unchanged.

Use one line per task, with fields separated by vertical bars.

    A | Survey | 1 |
    B | Excavation | 3 | A
    C | Prepare steel | 2 | A
    D | Inspection | 1 | B,C

Place predecessors first. IDs use up to eight letters, digits, underscores or hyphens. Durations are positive whole working days. The planner supports 60 activities and finish-to-start links without lag. It assumes unlimited resources and does not model holidays. Day zero is the start boundary. Red activities have zero total float. Dashed arrows take no time.

**Copy your input before changing examples or closing the page.** Edits stay in memory. Use Print / PDF for a report. Check print preview for wide networks. For dense diagrams, verify dependencies against the input because arrows can overlap.

## Windows desktop source (experimental)

The legacy executable predates these fixes. The browser release does not include a new Windows binary. Qt startup failed during local offscreen testing, and some legacy icon folders are absent. Avoid the demo login, which uses an external test service.

Install Python and [Graphviz for Windows](https://graphviz.org/download/), add Graphviz bin to PATH and run in PowerShell from the project folder.

    python -m venv .venv
    .\.venv\Scripts\python -m pip install -r requirements.txt
    dot -V
    .\.venv\Scripts\python dash.py

For Excel import use four columns in order, Task ID, Task Name, Duration, Predecessors. Use unique integer IDs. Desktop predecessors are comma-separated **earlier task row numbers** starting at 1, excluding the header. Keep rows contiguous. Saving writes to Downloads/application under your home directory. Use a new project name to avoid replacing a previous workbook.

## Tests and feedback

Run the browser calculation checks with Node.js 20 and the desktop validation and workbook tests with the Python environment above.

    node test_planner.cjs
    .\.venv\Scripts\python -m unittest -v

[Report a problem or share a use case](https://github.com/makhanjaiswalonair/AOA-Network-making-Windows-Software/issues/new). Include the version, browser or OS, anonymized example, expected finish and observed result. If you tried this in a course or on a job, describe what you used it for and what would make it more useful. Leave out client names and confidential data.

## License

No open-source license has been selected.

## Contributors
- Makhan Jaiswal  
  Lead Developer and Architect
- Shashank Kosta
  UI Designer and Developer
- Shreyansh Jain
  UI Designing and Add on
- Aditya Kumar
  Helper
