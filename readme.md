# Examples Repository

This repository contains example clients and integrations for the API, organised by **programming language**.

Each language has its own folder with runnable examples and minimal setup.

---

## 📁 Repository Structure

```
.
├── python/
│   ├── example.py
│   └── .env        # you create this
├── (more languages coming soon)
└── README.md
```

- Each top-level folder represents a **language**
- Currently available:
  - **Python**

---

## 🔐 Environment Configuration

Each language folder expects its **own `.env` file**.

You must create this file yourself — it is **not** committed to the repo.

### Required environment variables

```
API_KEY=your_api_key_here
BASE_URL=https://gnolldeep95.fly.dev
```

- `API_KEY`  
  Your personal API key

- `BASE_URL`  
  The base URL of the API  
  - Usually: `https://gnolldeep95.fly.dev`

---

## 🐍 Python Example

```
cd python
# create a .env file and add your values
```

Then edit `.env` and add your values.

Run the example:

```
python example.py
```

(Exact commands may vary depending on the example.)

---

## ➕ Adding New Languages

To add a new language:
1. Create a new folder at the repo root (e.g. `go`, `js`, `rust`)
2. Include:
   - One or more example files
   - Instructions in a local README or comments
3. Document any language-specific setup

---

## 🧭 Notes

- Do **not** commit `.env` files
- Examples assume a running API at `BASE_URL`
- These examples are intended to be minimal and easy to adapt

---

If you’re unsure where to start, the **Python example** is the reference implementation.
