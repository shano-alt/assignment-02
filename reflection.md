# Reflection on Environment Setup

Setting up the Django environment was a practical learning experience. I started by ensuring the correct Python version was installed, and created a virtual environment to isolate project dependencies. Initially I installed Django globally by mistake — this caused confusion when switching projects — so I recreated and activated the virtual environment and reinstalled Django there. 

Creating the project and templates was straightforward: I used Django's `startproject` and `startapp` commands, and set a `templates` directory in `settings.py`. I ran into a template-not-found error at first because `DIRS` wasn't set; adding the templates path solved it. Running the development server worked after applying migrations. The Git setup required switching to SSH to avoid repeated credential prompts; once the SSH key was added to GitHub, pushing became smooth. 

Overall the process improved my familiarity with virtual environments, Django project structure, template inheritance, and the Git workflow. The small errors I encountered taught me how to read error messages and fix common configuration issues quickly.
