# ISYE 466/566: Analysis and Design of Supply Chain Systems

**Syllabus · Fall 2026 · Public edition**

*This syllabus is archived as distributed in Fall 2026, except that teaching assistant details have been removed. This syllabus was prepared with the assistance of Claude (Anthropic). The instructor is responsible for all content and any errors.*

---

**Term**: Fall 2026

**Credit hours**: 3

**Classroom**: Engineering Building 358 and Logistics Lab (EB 251)

**Days and times**: Monday/Wednesday, 12:30 pm -- 1:45 pm

**Format**: In person

**Instructor**:

-   Name: Dr. Ziteng Wang

-   Office: EB 240

-   Email: <zwang3@niu.edu>

-   Phone: (815) 753-9971

-   Office hours: Wednesday 2:00 pm -- 3:00 pm, or by appointment

**Course description**: (from the NIU catalog) Analysis of material and information flows in complex production-distribution networks. Provide the knowledge and the tools necessary to develop, implement, and sustain strategies for designing supply chains, with a focus on the use of analytical modeling techniques to understand and manage supply chains. Topics include planning demand and supply, inventory management, transportation, network design and facilities decisions, and coordination in a supply chain.

**Fall 2026 course description**: This course develops the analytical toolkit for designing and operating supply chains: strategic fit and supply chain drivers, network design and facility location, demand forecasting, aggregate planning, cycle and safety inventory, product availability, transportation, and coordination. Each topic is taught as a modeling problem --- what decision is being made, what data it requires, and what the model can and cannot tell you. To build these models, the course integrates generative AI tools alongside Excel with Solver and Python in Google Colab.

**Prerequisites**:

-   (Catalog requirement) ISYE 440 or consent of department (for ISYE 466); ISYE 540 or consent of department (for ISYE 566)

-   (Highly necessary) Spreadsheet skills (Microsoft Excel or equivalent)

-   (Highly necessary) Basic generative AI skills (AI-assisted coding, prompt writing, etc.)

-   (Recommended) Basic computer coding skills --- no prior Python experience is assumed

-   (Recommended) Probability and statistics

**Textbook**:

-   [Supply Chain Management: Strategy, Planning, and Operation](https://www.pearson.com/en-us/subject-catalog/p/supply-chain-management-strategy-planning-and-operation/P200000012829/9780135350294), 8th Edition, Sunil Chopra, Pearson Education, 2026.

> Note: The 8th edition renumbers several chapters relative to the 7th. All chapter references in this syllabus and in course materials follow the **8th** edition.

**Software**:

-   **Microsoft Excel with the Solver add-in.** Available to all NIU students. This is the textbook's native environment and the format of most in-class examples.

-   **Python in Google Colab.** No installation required; runs in a browser with a Google account. Used for larger models, data handling, and optimization.

-   **Generative AI tools** (ChatGPT, Gemini, Claude, or equivalent). See the AI policy below.

**Course objective**: To provide students with the ability to analyze complex production-distribution networks, to teach the use of mathematical models to solve the strategic, tactical, and operational decision problems associated with supply chains, and to develop the skill of building and verifying those models with modern computational and AI tools.

**Learning outcomes**: Upon completion of this course, a student should be able to do the following:

-   Describe the structure, strategy, drivers, and metrics of a supply chain.

-   Understand and use quantitative models for supply chain network design.

-   Understand and use quantitative models for demand and supply planning.

-   Understand and use quantitative models for inventory management.

-   Understand and use quantitative models for transportation decisions.

-   Build supply chain models in Excel and Python with the assistance of AI tools.

**Relation to undergraduate program outcomes.** This course contributes to the following outcomes of the undergraduate program:

1.  An ability to identify, formulate, and solve complex Industrial and Systems Engineering problems by applying principles of engineering, science, and mathematics.

2.  An ability to apply engineering design to produce solutions that meet specified needs with consideration of public health, safety, and welfare, as well as global, cultural, social, environmental, and economic factors.

3.  An ability to communicate effectively with a range of audiences.

4.  An ability to recognize ethical and professional responsibilities in engineering situations and make informed judgements, which must consider the impact of engineering solutions in global, economic, environmental, and societal contexts.

5.  An ability to function effectively on a team whose members together provide leadership, create a collaborative and inclusive environment, establish goals, plan tasks and meet objectives.

6.  An ability to acquire and apply new knowledge as needed, using appropriate learning strategies.

**Relation to graduate program outcomes.** This course contributes to the following outcomes of the graduate program:

A.  An ability to define and formulate Industrial and Systems Engineering problems.

B.  An ability to apply math and scientific tools to define, design, predict, improve, and optimize system performance.

C.  An ability to independently learn advanced topics in Industrial and Systems Engineering.

D.  An ability to conduct research or a project professionally and ethically.

E.  An ability to effectively communicate ideas/concepts and research findings through technical reports and professional presentations.

**Assignments and Grading**:

-   **Homework: 25%**

    -   Homework must be completed individually.

    -   No late homework will be accepted.

-   **Midterm exam: 25%**

    -   Time: Wednesday, October 14, in class (12:30 pm -- 1:45 pm).

    -   Location: EB 251.

-   **Final exam: 25%**

    -   Time: Monday, December 7, 12:00 pm -- 1:50 pm (university exam schedule).

    -   Location: EB 251.

-   **Project: 25%**

    -   Students may complete the project individually or in teams of two.

    -   A list of case studies will be provided. Students may choose a case study from the list or use one found elsewhere, which must be approved by the instructor.

    -   Project sign-up and proposal due: Friday, October 30, 11:59 pm.

    -   Project presentation: Wednesday, December 2, in class.

    -   Project report due: Friday, December 11, 11:59 pm.

-   **Bonus: 0 -- 4 points**

    -   The bonus assignment is optional.

    -   The bonus assignment is a 15-minute in-class presentation. The topic is the supply chain strategy, planning, and operation of a well-known company (such as Apple, IKEA, or Zara). Present your findings to the class.

    -   The bonus assignment can be done individually or by a group of two students.

    -   Students should sign up with the instructor and get approval for the topic to be presented.

    -   There will be no more than one presentation in each class. Once all available spots are signed up, no more presentations will be accepted.

-   Each student will receive a letter grade based on their cumulative percentage score according to the following scale:

    -   A 94 -- 100

    -   A- 88 -- 93.99

    -   B+ 82 -- 87.99

    -   B 76 -- 81.99

    -   B- 70 -- 75.99

    -   C+ 64 -- 69.99

    -   C 58 -- 63.99

    -   C- 52 -- 57.99

    -   D 46 -- 51.99

    -   F 0 -- 45.99

-   **Exam policies:**

    -   Students must complete the exams individually. Receiving help from others or giving help to others is strictly prohibited. No late work will be accepted.

    -   Students must contact the instructor ahead of time if unable to take an exam within its specified time frame, except for medical or other emergencies, after which proper documentation will be required.

    -   No make-up exams will be allowed without the instructor's approval.

    -   Specific instructions for each exam --- including what materials and tools are permitted --- will be announced in advance of the exam.

**Tentative course schedule**: All chapter numbers refer to Chopra, 8th edition.

| Week | Date(s) | Monday | Wednesday |
|---|---|---|---|
| 1 | 08/24, 08/26 | Course overview. Tools and AI workflow for this course. | Introduction to supply chain. |
| 2 | 08/31, 09/02 | Review of optimization modeling | Understand the supply chain |
| 3 | 09/07, 09/09 | **No class. Labor Day.** | Review of linear programming solver and computation |
| 4 | 09/14, 09/16 | Strategic fit | Supply chain drivers and metrics |
| 5 | 09/21, 09/23 | Distribution network | Distribution network |
| 6 | 09/28, 09/30 | Network design | Network design |
| 7 | 10/05, 10/07 | Network design | Midterm exam review |
| 8 | 10/12, 10/14 | Demand forecasting | **Midterm exam. In class.** |
| 9 | 10/19, 10/21 | Demand forecasting | Aggregate planning. **Project sign-up and proposal due 10/23.** |
| 10 | 10/26, 10/28 | Aggregate planning | Inventory |
| 11 | 11/02, 11/04 | Inventory | Inventory |
| 12 | 11/09, 11/11 | Inventory | Transportation |
| 13 | 11/16, 11/18 | Transportation | Advanced topics |
| 14 | 11/23, 11/25 | Final exam review | **No class. Thanksgiving break.** |
| 15 | 11/30, 12/02 | Advanced topics | **Project presentations.** |
| 16 | 12/07 -- 12/11 | **Final exam: Monday, December 7, 12:00 pm -- 1:50 pm, EB 211.** | **Project report due Friday, December 11, 11:59 pm.** |

**Policy on artificial intelligence and generative tools**:

-   **Encouraged and integrated use.** In this course, students are permitted and encouraged to use Artificial Intelligence (AI) tools, including generative AI (e.g., ChatGPT, Gemini, Claude), AI coding assistants, and other automated systems. Learning to leverage AI effectively is an emerging and essential skill; therefore, you are expected to experiment with these tools to identify their benefits and limitations.

-   **Student responsibility for content.** While AI is a powerful tool for augmenting human decision-making and brainstorming, it is not a replacement for your own critical thinking. You are fully responsible for any work you submit, including AI-generated content. You must verify all information to ensure it does not contain "hallucinations," factual errors, biased information, or unethical content. You are required to thoroughly read and certify the accuracy and suitability of every submission.

-   **Disclosure of usage.** To maintain academic transparency, you must disclose if you used AI in your work. Every assignment that utilizes AI must include a clear explanation of how the tool was used in your process (e.g., for brainstorming, drafting, debugging code, or refining style) and which specific platforms were employed. Failure to acknowledge the use of these tools may be considered a violation of academic honesty policies.

-   **Scientific defense of work.** You must be prepared to explain and scientifically defend all aspects of your work product, including content originally generated by an AI. Because AI often lacks critical thinking and can produce inaccurate outputs, you must be able to argue a rationale for why the AI-generated portions of your assignment are appropriate, accurate, and scientifically sound.

-   **Documentation and chat history requirements.** For any work involving chat-based AI tools (such as ChatGPT, Gemini, Claude, or Grok), you must provide a sharable link to the complete chat and prompt history. This documentation must:

    -   Be referred to directly within your assignment.

    -   Include the entire exchange and the specific input parameters/prompts used to guide the tool.

    -   Remain accessible for the duration of the entire semester for instructor review.

**Academic integrity statement**: Good academic work must be based on honesty. The attempt of any student to present as his or her own work that which he or she has not produced is regarded by the faculty and administration as a serious offense. Students are considered to have cheated if they copy the work of another during an examination or turn in a paper or an assignment written, in whole or in part, by someone else. Students are guilty of plagiarism, intentional or not, if they copy material from books, magazines, or other sources without identifying and acknowledging those sources or if they paraphrase ideas from such sources without acknowledging them. Students guilty of, or assisting others in, either cheating or plagiarism on an assignment, quiz, or examination may receive a grade of F for the course involved and may be suspended or dismissed from the university.

**Americans with disabilities and non-discrimination statement**: If you need an accommodation for this class, please contact the Disability Resource Center as soon as possible. The DRC coordinates accommodations for students with disabilities. It is located in the Campus Life Building, Suite 180, and can be reached at 815-753-1303 or drc@niu.edu.

Also, please contact me privately as soon as possible so we can discuss your accommodations. Please note that you will not be required to disclose your disability, only your accommodations. The sooner you let me know your needs, the sooner I can assist you in achieving your learning goals in this course.

**Active-duty military and veterans statement**: If you are a veteran, on active duty, in the reserves, or a spouse or dependent, and an aspect of your present or prior service makes it difficult for you to fulfill the requirements of the course, keep me informed about your situation and I will work with you. For service members, should you receive military orders during the semester or know of classes that will be missed due to service commitments, please speak with your instructor as soon as possible to request accommodations. The Office of Military and Veteran Services serve as a central resource for our unique and diverse population of students at Northern Illinois University. By developing student-centered programming and providing excellent customer service, we strive to enhance the learning environment and develop a culture of inclusion for all military students. The Military and Veteran Services department can be reached at (815) 753-0691, mss@niu.edu, or Military and Veteran Services - NIU - Northern Illinois University.

**Syllabus change policy statement**: This syllabus is a guide and every attempt is made to provide an accurate overview of the course and its requirements. However, certain circumstances may make it necessary for me to modify the syllabus during the semester for your benefit, and the changes may depend, in part, on course progress and our needs. I will announce any change to the syllabus as early as possible so that you can adjust your schedule. The department/school will also be notified of any change.

**Mental health and well-being statement**: I understand that college students may experience a range of academic, social, and personal stressors, which can be overwhelming. You are not alone. Well-being at NIU offers resources, programs, and services. If you or someone you know need assistance with comprehensive or crisis mental health support, Counseling and Consultation Services (CCS) at 815-753-1206 is ready to help 24 hours a day, 7 days a week. Additionally, the National Suicide Prevention Lifeline can be reached at 988.
