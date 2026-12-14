# Contribution Guidelines

Follow these instructions to complete and submit your assignments.

## 1. Fork the Repository

- Open the [original repository](https://github.com/jaffery0605/awesome-ai-learn).
- Click **Fork**.
- Create a fork under your GitHub account.

You only need to fork the repository once.

## 2. Clone Your Fork

```bash
git clone https://github.com/<your-username>/awesome-ai-learn.git
cd awesome-ai-learn
```

Replace `<your-username>` with your GitHub username.

## 3. Configure the Upstream Repository

```bash
git remote add upstream https://github.com/jaffery0605/awesome-ai-learn.git
git remote -v
```

- **origin:** Your personal fork.
- **upstream:** The original repository.

## 4. Complete Your Assignment

Work directly on the `main` branch of your fork.

```bash
git switch main
```

Navigate to the assigned folder and read its README.

- Follow the implementation requirements.
- Complete the provided TODOs.
- Preserve the required function signatures.
- Run the provided test cases.
- Do not modify test cases to bypass failures.
- Do not modify unrelated assignments.
- Never commit credentials or API keys.

## 5. Commit Your Changes

```bash
git status
git diff
git add <modified-files>
git diff --staged
git commit -m "feat: complete assignment"
```

Use meaningful commit messages describing your changes.

## 6. Push Your Changes

```bash
git push origin main
```

This pushes your implementation to your personal fork.

## 7. Submit a Pull Request

Open GitHub and create a Pull Request with the following configuration:

| Field | Value |
|---|---|
| Base repository | jaffery0605/awesome-ai-learn |
| Base branch | learners/your-name |
| Head repository | your-username/awesome-ai-learn |
| Compare branch | main |

Your mentor will provide your assigned learner branch name.

Include the following in your Pull Request description:

- Assignment name.
- Implementation summary.
- Test results.
- Challenges or known limitations.

Never submit a Pull Request to the original repository's main branch.

## 8. Address Review Feedback

If your mentor requests changes, update your implementation, run the tests and push your changes again.

```bash
git add <modified-files>
git commit -m "fix: address review feedback"
git push origin main
```

The existing Pull Request will automatically be updated.

## 9. Start Your Next Assignment

Wait until your previous assignment has been merged and your mentor confirms that the next assignment is available.

Synchronize your local main branch with your assigned learner branch.

```bash
git switch main
git fetch upstream
git merge upstream/learners/<your-name>
git push origin main
```

If a merge conflict occurs, contact your mentor before proceeding.

Complete the next assignment and follow the same submission process.

## General Guidelines

- Understand every line of code you submit.
- Write clean, readable and maintainable code.
- Refer to official documentation.
- Be prepared to explain your implementation.
- Do not modify the provided folder structure unless instructed.

An assignment is considered complete when the required tests pass and your mentor approves and merges your Pull Request.