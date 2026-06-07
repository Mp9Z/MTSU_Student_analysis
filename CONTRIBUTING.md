# Contributing to MTSU Student Analytics Dashboard

## Code of Conduct

Be respectful and supportive of all contributors. All interactions should be professional and inclusive.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR-USERNAME/MTSU_Student_analysis.git`
3. Create a feature branch: `git checkout -b feature/your-feature-name`
4. Set up development environment following [DEVELOPMENT.md](DEVELOPMENT.md)

## Development Process

### Commits
- Use conventional commits: `feat:`, `fix:`, `docs:`, `style:`, `refactor:`, `test:`, `chore:`
- Keep commits atomic and focused
- Write meaningful commit messages

### Code Quality
- Backend: Follow PEP 8 style guide
- Frontend: Use ESLint + Prettier
- Add tests for new features
- Update documentation as needed

### Pull Request Process
1. Ensure all tests pass: `pytest` (backend), `npm test` (frontend)
2. Update documentation if needed
3. Create a descriptive PR with examples
4. Link related issues
5. Request review from maintainers
6. Address review feedback

## Testing

### Backend
```bash
cd backend
pytest --cov=app
```

### Frontend
```bash
cd frontend
npm test
```

## Documentation

- Update README.md for user-facing changes
- Update DEVELOPMENT.md for developer setup changes
- Add docstrings to Python functions
- Add comments for complex logic

## Reporting Issues

Include:
- Clear title and description
- Steps to reproduce
- Expected vs actual behavior
- Environment (OS, Python version, Node version)
- Error messages/logs

## Questions?

- Check documentation first
- Search existing issues
- Create a new discussion or issue

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

Thank you for contributing! 🎉
