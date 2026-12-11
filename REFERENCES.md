# References

**ISYE 466/566 · Analysis and Design of Supply Chain Systems · Fall 2026 · Public edition**

*This reference list was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

## Origin of the materials

The lecture notes, readings, handouts, labs and assignments were written for this course by the instructor with the assistance of Claude (Anthropic), building on the instructor's prior offerings of the course. No passage is copied from a textbook. Where a note or notebook works a textbook example, it says so and cites the example by number. Company readings cite their sources, with dates, in their final sections.

## Textbook (optional reference)

Chopra, S. *Supply Chain Management: Strategy, Planning, and Operation*, 8th ed. Pearson Education, 2026.

| Topic in this course | Chopra (8th ed.) chapter |
|---|---|
| Supply chain strategy | 1 Understanding the Supply Chain; 2 Achieving Strategic Fit in a Supply Chain; 3 Supply Chain Drivers and Financial Performance |
| Distribution networks, network design | 4 Network Design in the Supply Chain |
| Demand forecasting | 6 Demand Forecasting in a Supply Chain |
| Aggregate planning, S&OP | 7 Planning Supply in a Supply Chain: Aggregate Planning; 8 Sales and Operations Planning in a Supply Chain |
| Inventory | 10 Managing Economies of Scale in a Supply Chain: Cycle Inventory; 11 Managing Uncertainty in a Supply Chain: Safety Inventory; 12 Growing Supply Chain Profits Using Product Availability |
| Transportation | 13 Transportation in a Supply Chain |

Chapter titles were checked against the publisher's 8th-edition chapter slides.

## Named models, methods and results

- Arntzen, B. C., Brown, G. G., Harrison, T. P., & Trafton, L. L. (1995), cited in `lectures/04-network-design/network-design-procedure-lecture-note.md` (full entry there).
- Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5–32.
- Brown, R. G. (1959). *Statistical Forecasting for Inventory Control*. McGraw-Hill.
- Dantzig, G. B. (1963). *Linear Programming and Extensions*. Princeton University Press.
- Harris, F. W. (1913). How many parts to make at once. *Factory, The Magazine of Management*, 10(2), 135–136, 152.
- Hitchcock, F. L. (1941). The distribution of a product from several sources to numerous localities. *Journal of Mathematics and Physics*, 20, 224–230.
- Holt, C. C. (2004). Forecasting seasonals and trends by exponentially weighted moving averages. *International Journal of Forecasting*, 20(1), 5–10. (Reprint of a 1957 Office of Naval Research memorandum.)
- Stigler, G. J. (1945). The cost of subsistence. *Journal of Farm Economics*, 27(2), 303–314.
- Winters, P. R. (1960). Forecasting sales by exponentially weighted moving averages. *Management Science*, 6(3), 324–342.

## Data

- **Champagne sales (Perrin Frères).** A standard teaching series, commonly attributed to Makridakis and Wheelwright. Copy used: `monthly_champagne_sales.csv` in the `jbrownlee/Datasets` repository, https://github.com/jbrownlee/Datasets. File here: `lectures/05-demand-forecasting/data/champagne_sales.csv`.
- **Dominick's Finer Foods.** Store-level scanner data made available by the James M. Kilts Center for Marketing, University of Chicago Booth School of Business, which provides the data for academic purposes and requires acknowledgment of the source. Files here: `lectures/05-demand-forecasting/data/dominicks_*.csv` (extracts used in the course).
- **Plastics product A.** Makridakis, S., Wheelwright, S. C., & Hyndman, R. J. (1998). *Forecasting: Methods and Applications* (3rd ed.). John Wiley & Sons, Exercise 3.5, as distributed in the R package `fma`. File here: `homework/data/plastics_product_A.csv`.
- **Textbook examples.** SunOil, Steel Appliances, TelecomOne and HighOptic (Ch. 4), Red Tomato Tools (Chs. 7 and 8) and the Chapter 10 and 13 examples are cited to Chopra (8th ed.) wherever their data appear.
- **Tallgrass Pump Company** and the SHIELD Illinois worked example: invented or illustrative data constructed for teaching, as stated in each file.

## Software

- Fourer, R., Gay, D. M., & Kernighan, B. W. (2003). *AMPL: A Modeling Language for Mathematical Programming* (2nd ed.). Duxbury Press.
- amplpy, the AMPL Python interface: https://github.com/ampl/amplpy
- Gurobi Optimizer, Gurobi Optimization, LLC: https://www.gurobi.com
- Wächter, A., & Biegler, L. T. (2006). On the implementation of an interior-point filter line-search algorithm for large-scale nonlinear programming. *Mathematical Programming*, 106(1), 25–57. (Ipopt.)
- PuLP: https://github.com/coin-or/pulp
- Harris, C. R., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362.
- McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61.
- Virtanen, P., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.
- Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95.
- Pedregosa, F., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.
- Seabold, S., & Perktold, J. (2010). Statsmodels: Econometric and statistical modeling with Python. *Proceedings of the 9th Python in Science Conference*, 92–96.

## Document-level sources

Each of the following carries its own sources section with dated, document-specific references:

| Document | Section |
|---|---|
| `lectures/02-optimization-review/ISYE466-566_S3-S5_Notes_Optimization_Review.md` | Sources and References |
| `lectures/03-distribution-networks/Distribution-Networks-Amazon-lecture-note.md` | 6. Sources |
| `lectures/04-network-design/SHIELD-Illinois-network-design-lecture-note.md` | 9. Sources and status |
| `lectures/04-network-design/network-design-procedure-lecture-note.md` | References |
| `lectures/04-network-design/indexing-convention-capacitated-plant-location.md` | Sources and References |
| `lectures/05-demand-forecasting/Forecasting-Standard-Procedure.md` | Sources and References |
| `lectures/07-inventory/ch10-L1-cycle-inventory-fixed-costs-lecture-note.md` | Sources and References |
| `lectures/07-inventory/ch10-L2-cycle-inventory-price-discounts-lecture-note.md` | Sources and References |
| `lectures/08-transportation/ch13-transportation-lecture-note.md` | Sources (closing line) |
| `lectures/08-transportation/ch13-walmart-amazon-transportation-note.md` | Sources (closing line) |
| `readings/*.md` | Final section of each reading |
