# Progress notes

Notes for picking this project up on another computer, or in a new Claude session.

## How we're working
I'm building this project myself, with Claude as a mentor. Claude explains each step in small sub-steps (code, what each line does, expected output). I type the code myself and send the output back for review. Claude shouldn't write the project code for me.

**To continue with Claude:** open this folder and say:
"Read PROGRESS.md and keep mentoring me from where I stopped."

## The plan
1. Set up the environment
2. Load the PDFs and extract the text
3. Split the text into chunks (500–1,000 characters, ~100 characters of overlap)
4. Create embeddings (`all-MiniLM-L6-v2` with sentence-transformers)
5. Store the vectors in ChromaDB (persistent storage)
6. Retrieve the top 4–5 chunks for a question
7. Build the prompt and generate an answer with Claude, citing the file and page
8. Add a Streamlit interface: upload, chat, and a "Sources" section
9. Test and improve with 10–20 questions whose answers I know

Day 1: Steps 1–6, a script that prints the retrieved chunks. Day 2: Steps 7–9.

## Status
- [x] **Step 1: Setup.** `.venv` with Python 3.12, `requirements.txt`, and `check.py` to test the imports. The API key is in `.env`, which is git-ignored and must never be committed.
- [x] **Step 2: Load PDFs.** `load_pdfs(folder)` in `ingest.py` returns `{text, file, page}` for each page. It loads 9 pages.
  - Fix still to do: `ingest.py` line 10 uses `Path(PDF_FOLDER)`. It should be `Path(folder)`.
- [ ] **Step 3: Chunking.** Next: 3.1 `clean_text`, 3.2 `chunk_text(text, size, overlap)`, 3.3 `chunk_pages(pages)` (each chunk keeps its file and page), 3.4 test it and print the first 3 chunks, 3.5 answer the questions below.
  - Questions: Do chunks cut words in half? Are tiny last chunks useful? What would change with size 200 or 2000?
  - Planned improvement after that: avoid cutting words, and handle very short chunks.
- [ ] Steps 4–9

## Test data
These PDFs are in `data/pdfs/`:
- `nimbus_handbook.pdf` (5 pages): a made-up company, so Claude can't know these facts from its training
- `houseplant_guide.pdf` (4 pages)

Questions with known answers, for Step 9:
- How many days of annual leave do employees get? → 28 (handbook, page 3)
- Who founded Nimbus Robotics? → Lena Okafor and Tomas Varga (handbook, page 1)
- What's the home office allowance? → 600 euros (handbook, page 2)
- What do yellow lower leaves mean? → overwatering (plant guide, page 4)
- How often should I fertilise? → once a month, from spring to late summer (plant guide, page 3)

## Setup on a new computer
```
git clone https://github.com/ParuyrBaghyan/chat_with_pdf.git
cd chat_with_pdf
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Then create `.env` containing `ANTHROPIC_API_KEY=...`. It isn't in git, so it has to be created by hand.
