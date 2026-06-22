# PDF Extraction Pipeline - Quick Start Guide

Using **61400.pdf** (22-page research paper) as example

## 60-Second Setup

```bash
# 1. Navigate to project directory
cd /home/ubuntu/devops/pdfmd

# 2. Activate Python environment
source venv/bin/activate

# 3. Extract your PDF
python pdf_extraction_pipeline.py 61400.pdf
```

Done! Processing completes in ~5 minutes.

---

## What You Get

### Batched Output (Organized by Pages)
```
output/61400-extracted/
├── batch_001/
│   ├── page_0001/
│   │   ├── page_0001.md           ← Markdown text
│   │   ├── _page_0_Picture_2.jpeg ← Extracted figure
│   │   └── page_0001_meta.json    ← Metadata
│   └── page_0020/
├── batch_002/
│   └── page_0021/, page_0022/
└── extraction.log
```

### Merged Output (Complete Document)
```
output/61400-merged/
└── 61400-complete.md  ← All 22 pages in one file (344 KB)
```

---

## Common Use Cases

### Extract the Example PDF
```bash
python pdf_extraction_pipeline.py 61400.pdf
```

**Output:** ~944 KB total
- 22 markdown files (one per page)
- 6 JPEG images extracted
- Processing log with timing

### Extract Your Own PDF
```bash
python pdf_extraction_pipeline.py /path/to/your_research.pdf
```

### Custom Output Directory
```bash
python pdf_extraction_pipeline.py 61400.pdf --output-dir ./my_publications
```

### Adjust for Low-Memory Systems
```bash
# Smaller batches for systems with less RAM
python pdf_extraction_pipeline.py 61400.pdf --batch-size 5
```

### Resume Interrupted Processing
```bash
# If extraction was interrupted, resume from where it stopped
python pdf_extraction_pipeline.py 61400.pdf --resume
```

### Skip Merging (Keep Only Batched Output)
```bash
python pdf_extraction_pipeline.py 61400.pdf --skip-merge
```

---

## Real Numbers (61400.pdf)

| Metric | Value |
|--------|-------|
| PDF Size | 1.1 MB |
| Pages | 22 |
| Processing Time | 4.5 minutes |
| Output Size | 944 KB |
| Markdown Files | 22 |
| Images Extracted | 6 JPEGs |
| Per-Page Time | ~12 seconds |

---

## Checking Your Results

### View Processing Log
```bash
# Real-time progress
tail -f output/61400-extraction.log

# Full log
cat output/61400-extraction.log
```

### Verify Output
```bash
# List extracted pages
ls -lh output/61400-extracted/batch_001/

# Count extracted images
find output/61400-extracted -name "*.jpeg" | wc -l

# Check folder sizes
du -sh output/61400-extracted
du -sh output/61400-merged
```

### View Extracted Markdown
```bash
# Read first page
head -50 output/61400-extracted/batch_001/page_0001/page_0001.md

# View merged file
cat output/61400-merged/61400-complete.md

# Search for keyword
grep -n "figure" output/61400-merged/61400-complete.md
```

### View Extracted Images
```bash
# List images
find output/61400-extracted -name "*.jpeg"

# Open in image viewer
open output/61400-extracted/batch_001/page_0001/_page_0_Picture_2.jpeg  # macOS
xdg-open output/61400-extracted/batch_001/page_0001/_page_0_Picture_2.jpeg  # Linux
```

---

## Integration Examples

### Version Control
```bash
cd output/61400-extracted
git init
git add .
git commit -m "Add 61400 extraction"
git remote add origin https://github.com/yourorg/research.git
git push -u origin main
```

### Full-Text Search
```bash
# Simple grep search
grep -r "Northern Spotted Owl" output/61400-merged/

# Search with line numbers
grep -rn "figure" output/61400-extracted/

# Case-insensitive search
grep -ri "acoustic" output/61400-merged/
```

### Convert to PDF (requires pandoc)
```bash
# Convert merged markdown to PDF
pandoc output/61400-merged/61400-complete.md -o 61400-extracted.pdf

# Convert to DOCX
pandoc output/61400-merged/61400-complete.md -o 61400-extracted.docx

# Convert to HTML
pandoc output/61400-merged/61400-complete.md -o 61400-extracted.html
```

### Create Archive
```bash
# Zip everything
zip -r 61400-extraction.zip output/61400-extracted/
zip -r 61400-merged.zip output/61400-merged/

# Create tar.gz
tar -czf 61400-extraction.tar.gz output/61400-extracted/
```

---

## Understanding the Output

### Batch Structure (Why?)
- **Batch 001:** Pages 1-20 (organized, searchable)
- **Batch 002:** Pages 21-22

Benefits:
- Easier to manage large PDFs
- Can process/upload in chunks
- Preserves folder organization
- Keeps related pages together

### Merged File (Why?)
- Single 344 KB markdown file
- All 22 pages concatenated
- Separated by `---` page breaks
- Great for full-text search
- Easy to convert to other formats

**Use batched for:** Organizing, selective access, Git tracking  
**Use merged for:** Full-document search, conversion, sharing

---

## Troubleshooting

### "PDF not found"
```bash
# Verify file exists
ls -lh 61400.pdf

# Use absolute path
python pdf_extraction_pipeline.py /home/user/Downloads/61400.pdf
```

### "Module not found"
```bash
# Make sure environment is activated
source venv/bin/activate

# Reinstall if needed
pip install -r requirements.txt
```

### Processing Takes Too Long
```bash
# Normal! Marker prioritizes quality over speed
# Typical: 25-35 seconds/page
# This is intentional for research-grade extraction

# Monitor progress
tail -f output/61400-extraction.log
```

### Out of Memory
```bash
# Reduce batch size
python pdf_extraction_pipeline.py 61400.pdf --batch-size 5
```

### Partial Extraction (Was Interrupted)
```bash
# Resume from last completed batch
python pdf_extraction_pipeline.py 61400.pdf --resume
```

### PDF Won't Extract
```bash
# Verify PDF is readable
file 61400.pdf

# Try opening in PDF viewer first
# Ensure it's not corrupted or encrypted
```

---

## Production Workflow

### Daily Processing
```bash
#!/bin/bash
# process_pdfs.sh

cd /home/ubuntu/devops/pdfmd
source venv/bin/activate

# Process all PDFs in directory
for pdf in /path/to/incoming/*.pdf; do
    echo "Processing: $(basename $pdf)"
    python pdf_extraction_pipeline.py "$pdf" --output-dir ./publications
done

echo "All PDFs processed!"
```

### Run Overnight
```bash
# Run in background with nohup
nohup bash process_pdfs.sh > processing.log 2>&1 &

# Check progress later
tail -f processing.log
```

### Batch Processing Large Collection
```bash
# Split into smaller batches if needed
for pdf in /path/to/pdfs/*.pdf; do
    python pdf_extraction_pipeline.py "$pdf" &
    
    # Limit concurrent processes
    if [[ $(jobs -r -p | wc -l) -ge 2 ]]; then
        wait -n
    fi
done

wait
```

---

## Quick Reference Commands

```bash
# Setup (one time)
source venv/bin/activate

# Basic extraction
python pdf_extraction_pipeline.py 61400.pdf

# View help
python pdf_extraction_pipeline.py --help

# Custom output
python pdf_extraction_pipeline.py 61400.pdf --output-dir ./my_output

# Resume interrupted
python pdf_extraction_pipeline.py 61400.pdf --resume

# Check progress
tail -f output/61400-extraction.log

# View results
ls -lh output/61400-extracted/
cat output/61400-merged/61400-complete.md

# Search content
grep "keyword" output/61400-merged/61400-complete.md
```

---

## Example: Complete Workflow

```bash
# 1. Setup (one time)
cd /home/ubuntu/devops/pdfmd
source venv/bin/activate

# 2. Extract PDF
python pdf_extraction_pipeline.py 61400.pdf

# 3. Monitor progress (in another terminal)
tail -f output/61400-extraction.log

# 4. When complete, view results
ls -lh output/61400-extracted/
wc -l output/61400-merged/61400-complete.md

# 5. Search content
grep "Figure" output/61400-merged/61400-complete.md

# 6. Count images
find output/61400-extracted -name "*.jpeg" | wc -l

# 7. Version control
cd output
git add 61400-extracted/
git commit -m "Add 61400 research paper extraction"
git push
```

---

## Tips

✅ **Do:**
- Test with 61400.pdf first (22 pages, ~5 min)
- Check log file if something seems slow
- Use `--resume` if interrupted
- Keep batched output for organization
- Use merged output for searching

❌ **Don't:**
- Interrupt without saving state (use `--resume`)
- Run multiple extractions in parallel on same system
- Expect instant results (quality > speed)
- Delete batch folders (use merged if you want single file)

---

## Questions?

1. **Slow processing?** Check `output/61400-extraction.log` - this is normal
2. **Missing images?** Run completed - all PDFs will have some images extracted
3. **Want to restart?** Just run again - batches skip completed work
4. **Need single file?** Use merged output in `output/61400-merged/`

---

**Version:** 1.0  
**Status:** Production Ready  
**Example:** 61400.pdf (22 pages, real research paper)
