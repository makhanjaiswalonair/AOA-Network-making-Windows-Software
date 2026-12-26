# AOA Project Manager

AOA Project Manager turns a list of construction activities and their dependencies into an activity-on-arrow (AOA) diagram. Use it to see which tasks can run in parallel and which delays will push back the finish date.

**[Try AOA in your browser](https://makhanjaiswalonair.github.io/AOA-Network-making-Windows-Software/)** · [Share feedback](https://github.com/makhanjaiswalonair/AOA-Network-making-Windows-Software/issues/new?template=feedback.md)

Try the one-minute foundation challenge. When does a delay in steel preparation move the concrete pour? No installation or account is needed to try it. If the planner helps you, consider starring this repository.

**For planning teams at large construction and engineering companies**

Drawing and revising AOA diagrams by hand can be difficult when several contractors share a deadline. Use the planner to review one work package at a time. For example, a site engineer can show the excavation and reinforcement crews how late steel preparation can finish before it delays the concrete pour.

**For students at IIT Delhi and other engineering institutions**

The planner is designed to help students understand how an AOA network represents a construction schedule. Each solid arrow represents an activity, each numbered circle marks an event, and each dashed arrow shows a dependency that takes no time.

**[Download the offline browser planner](https://github.com/makhanjaiswalonair/AOA-Network-making-Windows-Software/releases/download/planner-v1.0.0/planner.html)** and open the saved HTML file in Edge. No account, installer or internet connection is needed after download. You can also open planner.html directly from a checkout.

![Foundation project showing the network and float table](preview.png)

## Classroom exercise for IIT Delhi students

Open **Foundation works** in the browser planner. Before editing the schedule, trace the two routes from the end of the survey to the start of reinforcement placement.

1. Predict whether the concrete pour will move if steel preparation takes five days instead of two.
2. Change activity C to five days. Compare its float (the time it can slip without delaying the project) with the original value.
3. Increase C to six days. Which route now controls the start of reinforcement placement? Explain why the project finish moves by only one day.

## Check your reasoning with two schedules

- **Foundation works** takes eight working days. Change steel preparation from two to five days. Its three days of float disappear, but completion stays at day eight. A sixth day delays the pour.
- **Interior fit-out** takes nine working days. Wiring and plumbing both control inspection. Speeding up just one will leave the completion date unchanged.

Use one line per task, with fields separated by vertical bars.

    A | Survey | 1 |
    B | Excavation | 3 | A
    C | Prepare steel | 2 | A
    D | Inspection | 1 | B,C

Place predecessors first. IDs use up to eight letters, digits, underscores or hyphens. Durations are positive whole working days. The planner supports 60 activities and finish-to-start links without lag. It assumes unlimited resources and does not model holidays. Day zero is the start boundary. Red activities have zero total float. Dashed arrows take no time.

**Copy your input before changing examples or closing the page.** Edits stay in memory. Use Print / PDF for a report. Check print preview for wide networks. For dense diagrams, verify dependencies against the input because arrows can overlap.

## Windows desktop

1. Download [AOA Windows source and launcher](https://github.com/makhanjaiswalonair/AOA-Network-making-Windows-Software/releases/download/windows-v1.1.0/AOA-Windows-1.1.0.zip) and extract it into a writable folder.
2. Install Python 3.12 with the Windows py launcher, or use uv. For diagrams, install [Graphviz for Windows](https://graphviz.org/download/) and add its bin folder to PATH. Check with 'dot -V' in a new terminal.
3. Double-click Start-AOA.cmd. It installs dependencies in .aoa312 and opens the dashboard. Allow internet access for setup. No login is required.

Use the launcher instead of the old AOA_Project_Manager.exe in the repository. That binary predates the fixes. The tested environment uses Python 3.12, PyQt5 5.15.11 and PyQt5-sip 12.17.0. Installing newer versions caused startup failures during Windows testing.

For Excel import use four columns in order, Task ID, Task Name, Duration, Predecessors. Use unique integer IDs. Desktop predecessors are comma-separated **earlier task row numbers** starting at 1, excluding the header. Keep rows contiguous. Saving writes to Downloads/application under your home directory. Use a new project name to avoid replacing a previous workbook.

## Tests and feedback

Run the browser calculation checks with Node.js 20 and the desktop validation and workbook tests with the Python environment above.

    node test_planner.cjs
    .\Start-AOA.cmd --smoke-test
    .\.aoa312\Scripts\python -m unittest -v

[Report a problem or share a use case](https://github.com/makhanjaiswalonair/AOA-Network-making-Windows-Software/issues/new). Include the version, browser or OS, anonymized example, expected finish and observed result. If you tried this in a course or on a job, describe what you used it for and what would make it more useful. Leave out client names and confidential data.

## License

AOA project source code is licensed under the [GNU General Public License version 3 only](LICENSE) (SPDX identifier GPL-3.0-only). Third-party dependencies retain their own licenses.

## Contributors
- Makhan Jaiswal  
  Lead Developer and Architect
- Shashank Kosta
  UI Designer and Developer
- Shreyansh Jain
  UI Designing and Add on
- Aditya Kumar
  Helper
