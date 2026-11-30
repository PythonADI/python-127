# Final Project: Your Own Django Website

You will design and build one complete website with Django. You choose the
theme. Everyone meets the same requirements, so two students can build very
different sites and both get full marks.

| | |
|---|---|
| **Work** | Individual |
| **Deadline** | Monday, 14 December 2026 |
| **Submit** | A link to your public GitHub repository |
| **Demo** | 5–10 minutes, live, after the deadline |
| **Grade** | 100 points + up to 10 bonus points |
| **To pass** | 60 points |

---

## 1. Choose a theme

Send your theme to your instructor **before you start**. Every theme needs the
same three kinds of model:

| Theme | Group | Main object | Reaction |
|---|---|---|---|
| Recipe book | `Category` | `Recipe` | `Comment` |
| Movie catalog | `Genre` | `Movie` | `Review` |
| Home library | `Author` | `Book` | `Review` |
| Event board | `Venue` | `Event` | `Comment` |
| Pet adoption | `Shelter` | `Pet` | `AdoptionRequest` |
| Travel diary | `Country` | `Trip` | `Comment` |

Your own idea is welcome if it has the same shape. Do not submit the bakery
site we built in class.

The examples below use the recipe book. Replace `Recipe` with your main object.

---

## 2. Put your project on GitHub

The final project has **its own repository** on your GitHub account. You do
not fork anything and you do not open a Pull Request.

> Replace `<your-username>` with your GitHub username, without the brackets.

**Step 1. Create the project.** Do this outside the folders of your homework
and course repositories.

```bash
uv init --no-package python-127-final-project
cd python-127-final-project
uv add django
uv run django-admin startproject mysite .
uv run python manage.py startapp recipes
uv run python manage.py startapp users
```

Do not forget `--no-package`, and the dot at the end of the `startproject`
line. `uv init` also creates a Git repository and a `.gitignore`. You can
delete `main.py`.

**Step 2. Create an empty repository on GitHub.** Go to
<https://github.com/new>:

- **Name:** `python-127-final-project`
- **Visibility:** Public
- Do **not** add a README, `.gitignore` or license. You already have them.

**Step 3. Make your first commit and push it.**

```bash
git add .
git commit -m "Create Django project"
git branch -M main
git remote add origin https://github.com/<your-username>/python-127-final-project.git
git push -u origin main
```

**Step 4. Commit every time something works.**

```bash
git add .
git commit -m "Add recipe detail page"
git push
```

### What goes in the repository

| Commit | Never commit |
|---|---|
| Your code, `templates/`, `static/` | `.venv/` |
| `migrations/` folders | `__pycache__/` |
| `pyproject.toml`, `uv.lock`, `.python-version` | Real passwords or private information |
| `README.md`, `.gitignore` | |
| `db.sqlite3` (for this project only) | |

We commit `db.sqlite3` so your sample data arrives with your code. Your
repository is public, so use made-up users and a password you **do not use
anywhere else**.

### What goes in `README.md`

1. The name of the site and 2–3 sentences about it.
2. How to run it: `uv sync`, then `uv run python manage.py runserver`.
3. A list of the features you built, including bonuses.
4. The username and password of two demo accounts: one admin and one normal
   user.
5. At least one screenshot.

### How to submit

1. Push your last commit before the deadline.
2. Open your repository link in a private browser window. If you can see your
   code there, your instructor can too.
3. Send the link to your instructor.

We grade the **last commit on `main` before the deadline**.

---

## 3. Requirements and points

### A. GitHub and project setup (15 points)

| Requirement | Points |
|---|---|
| Public repository with the right files (see section 2) | 4 |
| Complete `README.md` | 4 |
| At least 10 commits, on at least 4 different days, with clear messages | 5 |
| Code is organised into at least two apps | 2 |

`Add comment form` is a clear message. `update`, `fix` and `asdf` are not.

### B. Models (15 points)

| Requirement | Points |
|---|---|
| At least three models of your own, with suitable field types | 4 |
| Main object has a `ForeignKey` to its group; reaction has a `ForeignKey` to the main object | 3 |
| Main object and reaction each have an `author` (`settings.AUTH_USER_MODEL`) | 2 |
| Main object and reaction have `created_at` (`auto_now_add=True`) | 1 |
| Every model has `__str__` | 1 |
| One model method with your own logic (an `if` or a loop) | 2 |
| Migrations are committed and up to date | 2 |

<details>
<summary>Hint: a model method</summary>

```python
class Recipe(models.Model):
    ...
    minutes = models.PositiveIntegerField()

    def difficulty(self):
        if self.minutes <= 20:
            return "Easy"
        elif self.minutes <= 60:
            return "Medium"
        return "Hard"
```

In a template: `{{ recipe.difficulty }}`, without parentheses.
</details>

### C. Admin and sample data (5 points)

| Requirement | Points |
|---|---|
| All your models are registered, and the main one uses `list_display` | 2 |
| Realistic data: at least 3 groups, 8 main objects, 8 reactions, 2 normal users | 3 |

### D. Pages and URLs (15 points)

| Requirement | Points |
|---|---|
| Home page: all main objects, newest first | 3 |
| Detail page: all information about one object, with its reactions | 4 |
| Filter: show only the objects of one group | 3 |
| Search: find objects by name with a `GET` form | 2 |
| Every URL has a `name`, and a missing object shows a 404 page, not a crash | 3 |

You can use `pk` or `slug` in the detail URL. Be careful with Georgian names:
`slugify("ხაჭაპური")` gives an **empty** slug. `pk` is the easier choice.

### E. Templates and design (10 points)

| Requirement | Points |
|---|---|
| All pages extend one `base.html` with a shared menu | 3 |
| Links use `{% url %}`, and every page is reachable by clicking | 3 |
| Empty lists show a message (`{% empty %}` or `{% if %}`) | 1 |
| Your own CSS file in `static/`, and pages that are tidy and readable | 3 |

Bootstrap is allowed. You are graded on tidiness, not artistic talent.

### F. Forms (15 points)

| Requirement | Points |
|---|---|
| Create a main object with a `ModelForm` | 4 |
| Add a reaction on the detail page with a `ModelForm` | 3 |
| Edit a main object; the form opens already filled in | 3 |
| Delete a main object, with a confirmation page and a `POST` form | 3 |
| Wrong input shows error messages, and a successful `POST` ends with `redirect` | 2 |

Every `POST` form needs `{% csrf_token %}`.

<details>
<summary>Hint: edit and delete</summary>

Editing is like creating, but you give the form an `instance`:

```python
@login_required
def recipe_edit_view(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    form = RecipeForm(instance=recipe)

    if request.method == "POST":
        form = RecipeForm(request.POST, instance=recipe)
        if form.is_valid():
            form.save()
            return redirect("home")

    return render(request, "recipe_form.html", {"form": form})
```

To delete: `recipe.delete()`, only when `request.method == "POST"`.
</details>

### G. Accounts and permissions (15 points)

| Requirement | Points |
|---|---|
| Registration page | 3 |
| Login and logout work | 3 |
| Menu shows the username and Log out, or Log in and Register | 2 |
| Visitors can browse, but creating, editing, deleting and reacting need login | 3 |
| Only the author can edit or delete an object, **even by typing the URL** | 4 |

Hiding the Edit button is not enough. The view itself must check.

<details>
<summary>Hint: registration</summary>

```python
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def register_view(request):
    form = UserCreationForm()
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    return render(request, "register.html", {"form": form})
```
</details>

<details>
<summary>Hint: only the author</summary>

```python
from django.core.exceptions import PermissionDenied

recipe = get_object_or_404(Recipe, pk=pk)
if recipe.author != request.user:
    raise PermissionDenied
```
</details>

<details>
<summary>Hint: logging out</summary>

`LogoutView` accepts only `POST`. A normal link gives error 405, so use a
small form, as we did in class:

```html
<form method="POST" action="{% url 'logout' %}">
    {% csrf_token %}
    <button>Log out</button>
</form>
```
</details>

### H. Demo (10 points)

| Requirement | Points |
|---|---|
| Show every feature working | 3 |
| Explain the code your instructor points at | 4 |
| Make one small change live, for example add a field or change a filter | 3 |

---

## 4. Bonus (up to 10 points)

Bonus points count only if sections A–G together have at least 70 of 90
points.

| Bonus | Points |
|---|---|
| Profile page: one user's information and everything they created | 3 |
| Pagination on the home page | 3 |
| Tags with a `ManyToManyField`, and a page for each tag | 3 |
| Likes: a user can like an object once and take the like back | 4 |
| At least 5 useful tests that pass with `manage.py test` | 4 |

You can do as many as you like, but the bonus total stops at 10.

---

## 5. How grading works

### Before grading

Your project must pass these three checks:

1. The repository link opens.
2. After `git clone` and `uv sync`, the server starts with
   `uv run python manage.py runserver`.
3. You present the demo.

If check 1 or 2 fails, you get **24 hours** to fix it and lose **10 points**.
If you miss the demo without a good reason, the project is not graded.

### Points for each requirement

| What we see | You get |
|---|---|
| Works, and you can explain it | All the points |
| Partly works, or has a small bug | Half the points |
| Missing, or crashes | 0 |
| Works, but you **cannot explain it** | 0 |

### Penalties

| Problem | Points |
|---|---|
| Late submission | −10 per day, for up to 3 days; after that it is not accepted |
| `.venv/` is in the repository | −5 |
| Project copied from someone else | The whole project gets 0 |

### Summary

| Section | Points |
|---|---|
| A. GitHub and project setup | 15 |
| B. Models | 15 |
| C. Admin and sample data | 5 |
| D. Pages and URLs | 15 |
| E. Templates and design | 10 |
| F. Forms | 15 |
| G. Accounts and permissions | 15 |
| H. Demo | 10 |
| **Total** | **100** |
| Bonus | up to +10 |

Final grade = sections A–H + bonus − penalties, between 0 and 100.

| Final grade | Result |
|---|---|
| 90–100 | Excellent |
| 75–89.5 | Good |
| 60–74.5 | Satisfactory |
| Below 60 | Not passed |

---

## 6. Checklist before you submit

- [ ] My instructor approved my theme
- [ ] My repository is public and opens in a private browser window
- [ ] I cloned it into a **new folder**, ran `uv sync`, and the server started
- [ ] `uv run python manage.py makemigrations --check` says `No changes detected`
- [ ] `.venv/` and `__pycache__/` are not on GitHub
- [ ] My README has run instructions, features, demo accounts and a screenshot
- [ ] Both demo accounts can log in
- [ ] I tried to edit another user's object by typing the URL, and it was blocked
- [ ] I logged out and checked what a visitor can see and do
- [ ] I can explain every line
- [ ] I sent the link to my instructor

Test your clone like this, from outside your project folder:

```bash
git clone https://github.com/<your-username>/python-127-final-project.git test-clone
cd test-clone
uv sync
uv run python manage.py runserver
```
