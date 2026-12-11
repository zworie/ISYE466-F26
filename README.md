# ISYE 466/566: Analysis and Design of Supply Chain Systems

**Instructor:** Dr. Ziteng Wang, Department of Industrial and Systems Engineering, Northern Illinois University

**Term:** Fall 2026 (archived as taught) · **Public edition**

**Website:** https://zworie.github.io/ISYE466-F26/

This repository holds the public edition of a cross-listed undergraduate (ISYE 466) and graduate (ISYE 566) course on the analysis and design of supply chain systems. The course treats strategic fit and supply chain drivers, distribution network and network design, demand forecasting, aggregate planning and sales and operations planning, cycle and safety inventory, product availability, and transportation as modeling problems: what decision is being made, what data it requires, and what the model can and cannot tell the decision maker. Models are built in Excel with Solver and in Python in Google Colab, with AMPL for optimization, and generative AI tools are part of the stated workflow. The optional textbook is Chopra, *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed. (Pearson, 2026).

## Contents

| Folder | Contents |
|---|---|
| `syllabus/` | Fall 2026 syllabus, with schedule, grading and the course AI policy |
| `lectures/` | Lecture notes, Colab lab notebooks, slide PDFs and data, by topic |
| `readings/` | Company supply chain profiles (LEGO, Apple, Amazon, IKEA, Wayfair, Macy's, Ethan Allen), a furniture synthesis, and topic readings on distribution network design and SHIELD Illinois |
| `handouts/` | In-class discussion handouts, chapter concept maps and the Tallgrass network design exercise |
| `homework/` | Homework assignments (problem statements only) and data |
| `exam-prep/` | Midterm preparation guide and final exam study guide |
| `project/` | Course project requirements |
| `REFERENCES.md` | Textbook chapter map, named methods, data and software |

Every document is provided as Markdown (`.md`) and PDF (`.pdf`). Notebooks (`.ipynb`) run in Google Colab and are distributed without outputs.

## Schedule

Weeks and topics follow the Fall 2026 syllabus. Mondays and Wednesdays, 75 minutes each.

| Week | Topics | Related materials | Homework |
|---|---|---|---|
| 1 | Course overview; tools and AI workflow; introduction to supply chain | `readings/lego-supply-chain.md` | Homework 1 |
| 2 | Review of optimization modeling; understanding the supply chain | `lectures/02-optimization-review/` (notes) | |
| 3 | Review of the LP solver and computation (Monday: Labor Day) | `lectures/02-optimization-review/` (labs); `readings/apple-supply-chain.md` | |
| 4 | Strategic fit; supply chain drivers and metrics | `readings/` (furniture profiles and synthesis); `handouts/handout-design-your-furniture-supply-chain.md`; SunOil lab in `lectures/04-network-design/` | |
| 5 | Distribution network | `lectures/03-distribution-networks/`; `readings/distribution-network-designs.md`; `readings/amazon-supply-chain.md` | |
| 6–7 | Network design; midterm review | `lectures/04-network-design/`; `readings/SHIELD-Illinois-network-design-reading.md`; `handouts/tallgrass-linked-network-design-exercise.md`; `exam-prep/ISYE466-566_Midterm_Prep_Guide.md` | |
| 8 | Demand forecasting; midterm exam | `lectures/05-demand-forecasting/` | |
| 9 | Demand forecasting; aggregate planning | `lectures/05-demand-forecasting/`; `lectures/06-aggregate-planning/` | Forecasting homework (plastics) |
| 10 | Aggregate planning; inventory | `lectures/06-aggregate-planning/`; `lectures/07-inventory/` | Homework 5 |
| 11 | Inventory | `lectures/07-inventory/`; `handouts/ch10-*`, `handouts/ch11-concept-map-handout.md` | |
| 12 | Inventory; transportation | `handouts/ch12-concept-map-handout.md`; `lectures/08-transportation/` | Homework 6 |
| 13 | Transportation; advanced topics | `lectures/08-transportation/` | |
| 14 | Final exam review (Wednesday: Thanksgiving) | `exam-prep/ISYE466-566_Final_Study_Guide.md` | |
| 15 | Advanced topics; project presentations | `project/` | |
| 16 | Final exam; project report due | | |

Homework 2 to 4 and the materials for the two advanced-topics sessions are not part of this edition.

## For students

1. Read the lecture note for a topic first, then run its notebook. Each note and notebook states its learning objective and the Chopra chapter it maps to.
2. Open a notebook in Google Colab (File, Upload notebook, or open it from GitHub). Run the cells in order. Upload the data files or helper module the notebook names (for example, `forecast_toolkit.py`) when prompted.
3. The AMPL notebooks need an AMPL license UUID in the setup cell. Replace `YOUR-AMPL-LICENSE-UUID` with your own. A free AMPL Community Edition license is available at https://ampl.com/ce, and academic options are described at https://ampl.com/courses.
4. Homework that assigns textbook exercises lists them by number; the statements are in the textbook.

## For instructors

- Lecture notes open with a learning objective, the Chopra (8th ed.) chapter and learning objectives they map to, and the AI rule for the material. Labs follow the same header and a fixed solve sequence (load model, load data, choose solver, solve, check status, read solution).
- Most optimization labs have an Excel-with-Solver counterpart in the course; those workbooks are not included here.
- The course AI policy is in the syllabus. Assignment-level AI rules are stated in each assignment.
- Answer keys, solution notebooks, exams and practice exams are withheld. Instructors who wish to adopt the materials may contact the instructor for them.

## What this edition omits

Exams, practice exams and all answer keys and solution notebooks; instructor-only notes; Excel workbooks; the 2024 materials and publisher material (textbook slides, solutions manual and spreadsheets); teaching assistant and student information; and the AMPL course license.

## AI assistance

The materials were prepared with the assistance of Claude (Anthropic). Each document and notebook says so. The instructor is responsible for all content and any errors.

## Sources

See `REFERENCES.md`. Lecture notes and readings also carry their own sources sections.

## Suggested citation

Wang, Z. (2026). *ISYE 466/566: Analysis and Design of Supply Chain Systems, Fall 2026, public edition* [Course materials]. Department of Industrial and Systems Engineering, Northern Illinois University.

## License

Course documents: CC BY-NC-SA 4.0 (`LICENSE-CONTENT.md`). Code (notebooks and Python files): MIT (`LICENSE`). Third-party material, including textbook examples, data sets and trademarks, remains subject to its owners' terms. "Northern Illinois University" and "NIU" are trademarks of Northern Illinois University and identify the course only.

## Contact

Ziteng Wang, zwang3@niu.edu
