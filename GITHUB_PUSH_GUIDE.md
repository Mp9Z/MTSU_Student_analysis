# How to Push to GitHub

## Step 1: Create a GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **+** icon in the top-right corner → **New repository**
3. Fill in:
   - **Repository name**: `MTSU_Student_analysis`
   - **Description**: `Student Analytics & At-Risk Detection Dashboard`
   - **Visibility**: Public or Private
   - **Do NOT** initialize with README, .gitignore, or license (we already have these)
4. Click **Create repository**

## Step 2: Add GitHub Remote

In your project directory:

```bash
cd c:\Users\mahen\OneDrive\Documents\MTSU_Student_analysis

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/MTSU_Student_analysis.git

# Or if using SSH (requires SSH key setup):
# git remote add origin git@github.com:YOUR_USERNAME/MTSU_Student_analysis.git

# Verify remote
git remote -v
```

## Step 3: Push to GitHub

```bash
# Push main branch
git branch -M main
git push -u origin main

# Or if using older git (main vs master):
git push -u origin master
```

## Step 4: Set up GitHub (Optional but Recommended)

### 4a. Enable GitHub Pages (for documentation)
1. Go to repository Settings
2. Go to **Pages** section
3. Select **main** branch as source
4. Your docs will be available at: `https://YOUR_USERNAME.github.io/MTSU_Student_analysis/`

### 4b. Set up Branch Protection Rules
1. Go to Settings → **Branches**
2. Add rule for main branch:
   - Require pull request reviews
   - Require status checks to pass
   - Dismiss stale PR approvals

### 4c. Enable Actions (CI/CD)
1. Go to **Actions** tab
2. CI/CD workflow should run automatically on push
3. Check workflow status

## Step 5: Add Collaborators (If Needed)

1. Go to Settings → **Collaborators**
2. Click **Add people**
3. Search for usernames and select permission level

## Common Commands After Setup

```bash
# Make changes and commit
git add .
git commit -m "feat: update feature"

# Push to GitHub
git push

# Create a new branch for features
git checkout -b feature/new-feature
git push -u origin feature/new-feature

# Create Pull Request on GitHub UI
# (Click "Compare & pull request" on GitHub)

# Merge and delete branch
git checkout main
git merge feature/new-feature
git push
git branch -d feature/new-feature
git push origin --delete feature/new-feature
```

## Troubleshooting

### "fatal: remote origin already exists"
```bash
# Remove existing remote
git remote remove origin

# Then add new one
git remote add origin https://github.com/YOUR_USERNAME/MTSU_Student_analysis.git
```

### "permission denied (publickey)"
- Set up SSH key: [GitHub SSH Setup](https://docs.github.com/en/authentication/connecting-to-github-with-ssh)

### "everything up-to-date"
- New commits needed before pushing

### 403 Forbidden
- Check GitHub credentials or repository permissions

## After Push: What's Next?

1. **Create Issues** for bugs/features in GitHub Issues
2. **Create Discussions** for questions in GitHub Discussions
3. **Add documentation** to Wiki
4. **Configure webhooks** if integrating with other tools
5. **Set up branch protection** for quality control
6. **Monitor CI/CD** runs in Actions tab
7. **Invite collaborators** to contribute

## GitHub Repository URL

Once pushed, your repository will be at:
```
https://github.com/YOUR_USERNAME/MTSU_Student_analysis
```

Share this URL with others to clone or contribute!

## Tips for GitHub

- Write clear commit messages
- Use descriptive branch names
- Keep PRs focused and small
- Add documentation in README
- Use GitHub Issues for tracking
- Respond to feedback promptly
- Tag releases for versions

## Setting up SSH (Optional but Recommended)

If you get permission errors with HTTPS, use SSH:

```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your-email@example.com"

# Add to SSH agent
ssh-add ~/.ssh/id_ed25519

# Add public key to GitHub:
# Settings → SSH and GPG keys → New SSH key
# Paste contents of ~/.ssh/id_ed25519.pub
```

---

Need help? Check GitHub's [Documentation](https://docs.github.com)
