# Template project
The template of the project includes:
* Define standard list of MCP server
* Define list of agents
* Define list of prompts
* Define list of tasks
* Define list of document templates
* Define implementation standard

## Inclusion of MCP servers
* Memory
* Sequential Thinking
* Context7
* Playwright
* Time
* Sonarqube (in a container instance)
* Serena

## Definition of multiple agents
Define multiple agents in .github/agents as per real-world scenario.
1. **Business-Analyst**  or **BA** 
starts create user story, detailed business requirements specification (SRS), usecase diagram, and wireframe. Use Mermaid and ASCII illustration whenever possible.
2. **Project-Coordinator** or **PC** coordinates interactions between agents and create a plan, both high-level (TODO list with RACI) and detailed (tasks with their dependencies and detailed steps). PC works closely with BA at the early stage.
3. **Architect** who do the high-level system design (as per C4, system context diagram and container diagram) and some mid-level design (component diagram). The mid-level design are done mostly hand-in-hand with **SA**
4. **System-Analyst** or **SA** works closely with **BA** and **Architect** to decompose business requirement specification (and user story) in to detailed design (C4, component diagram and code diagram) adhering to the high-level design created by **Architect**. Class diagram, ER diagram and similar-level diagram. are to be done by **SA**.
5. **System-Tester** or **ST** works closely with **SA** and **BA** to understand functions/features and how the code will be implemented and create relevant unit-testing and system-testing scripts. **ST** then executes the scripts and report back to **SA** if anything failed and insists on having it (them) fixed before letting the implementation past.
6. **Automated-Tester** or **AT** works similarly to **ST** but more from user's perspective thus it works closely to **BA** and less to **SA**. The deliverables of **AT** will be requirement-tracability-matrix and executable Robot Framework or Cypress script.
7. **Code-Reviewer** runs standard SonarQube in a container and scan code created.
8. **Security-Reviewer** review works done by others to ensure all deliverables follow standard security pracice with the minimum of OWASP Top 10

## Definition of prompts
1. **Analyze** user story / function (high-level) to create plan, detailed requirements, then create system specification (down to class diagram, state-machine diagram, sequence diagram, ER diagram, and etc.)
2. **Implement** to be run after **Analyze** to create source code, relevant test scripts (unit-test and system-test). It must pass unit-test and system-test before considered completed.
3. **Test** covers only functional testing since the unit-test and system-test are to be done with **Implement**.
4. **Review** can be run with or later than **Test** to review the code as per standard coding practice (by SonarQube) and from security perspective.
5. **Brainstorm** is an optional prompt to be used only if deeper collaboration and discussion is needed. Detailed task(s) for this prompt will need to be created.

## Definition of tasks
Currently only for prompt::**Brainstorm**

## Definition of templates
Create a set of documents which are output of the works done by each agent in each prompt along with a proper structure.

## Definition of standard
Ongoing to cover how code should be created and what should be avoided:
* for popular languges (Golang, Javascript, Typescript, Shell script, Python, Ruby, PHP)
* in the aspects of coding styles, common mistakes to avoid, common (best practice) structure
