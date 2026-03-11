# Setting Up Git Repository

This guide will help you set up and push this project to GitHub.

## Prerequisites

- Git installed on your system
- GitHub account created
- Project code on your local machine

## Steps

### 1. Initialize Git Repository

Open a terminal in the project directory and run:

```bash
git init
```

### 2. Create .gitignore

The project already includes a `.gitignore` file that excludes:
- Virtual environments
- Python cache files
- Environment variables (.env)
- Database files
- Generated reports
- IDE-specific files

### 3. Make Initial Commit

```bash
# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Employee Training Analytics"
```

### 4. Create GitHub Repository

1. Go to [GitHub](https://github.com)
2. Click the "+" icon in the top right
3. Select "New repository"
4. Name it: `employee-training-analytics` (or your preferred name)
5. Add a description: "Analytics solution for monitoring employee training completion and compliance"
6. Choose visibility (Public or Private)
7. **Do NOT** initialize with README, .gitignore, or license (we already have these)
8. Click "Create repository"

### 5. Connect Local Repository to GitHub

Copy the commands from GitHub and run them:

```bash
# Add GitHub as remote
git remote add origin https://github.com/YOUR_USERNAME/employee-training-analytics.git

# Push to GitHub
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

### 6. Verify Upload

Refresh your GitHub repository page to see your code!

## Updating Your Repository

After making changes:

```bash
# Check status
git status

# Add changed files
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

## Branch Workflow (Recommended)

For new features:

```bash
# Create and switch to feature branch
git checkout -b feature/new-dashboard

# Make your changes...

# Commit changes
git add .
git commit -m "Add new dashboard feature"

# Push branch to GitHub
git push -u origin feature/new-dashboard
```

Then create a Pull Request on GitHub to merge into main.

## Useful Git Commands

```bash
# View commit history
git log --oneline

# View changes
git diff

# Undo uncommitted changes
git checkout -- filename

# View remote URL
git remote -v

# Pull latest changes
git pull origin main
```

## GitHub Best Practices

1. **Write clear commit messages**
   - Use present tense: "Add feature" not "Added feature"
   - Be specific about what changed

2. **Commit frequently**
   - Small, focused commits are better than large ones
   - Each commit should represent a logical unit of work

3. **Use branches for features**
   - Keep main branch stable
   - Develop features in separate branches

4. **Add a good README**
   - Project already has comprehensive README.md
   - Keep it updated as project evolves

5. **Use .gitignore**
   - Never commit sensitive data (.env files)
   - Don't commit generated files

## Collaboration

To collaborate with others:

1. **Add collaborators** (Settings → Collaborators)
2. **Review Pull Requests** before merging
3. **Use Issues** to track bugs and features
4. **Add branch protection rules** for main branch

## Troubleshooting

### Authentication Issues

If using HTTPS and having auth issues:

```bash
# Use SSH instead
git remote set-url origin git@github.com:YOUR_USERNAME/employee-training-analytics.git
```

Or configure Git credential manager:

```bash
git config --global credential.helper store
```

### Large File Warnings

If you get warnings about large files:

```bash
# Remove from git tracking
git rm --cached path/to/large/file

# Add to .gitignore
echo "path/to/large/file" >> .gitignore
```

## Next Steps

- Add GitHub Actions for CI/CD
- Set up branch protection rules
- Create issue templates
- Add project wiki
- Enable GitHub Discussions

Happy coding! 🚀
