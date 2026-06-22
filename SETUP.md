# PDF to Markdown Extraction Pipeline

**Production-ready pipeline for research PDF extraction with Marker**

This package converts research PDFs to publication-ready markdown with embedded figures. Uses Marker's vision-based layout analysis for high-quality extraction.

**Status:** ✅ Production Ready  
**Example PDF:** 61400.pdf (22 pages)  
**Test Results:** 100% success rate, 6 images extracted

---

## Quick Start (60 seconds)

```bash
source venv/bin/activate
python pdf_extraction_pipeline.py 61400.pdf
```

**Output appears in:**
- `output/61400-extracted/` - pages organized by batches
- `output/61400-merged/61400-complete.md` - single merged file
- `output/61400-extraction.log` - processing log

---

## Files in This Package

| File | Purpose |
|------|---------|
| `pdf_extraction_pipeline.py` | Main script - accepts any PDF as argument |
| `README_SETUP.md` | Full technical documentation |
| `QUICKSTART.md` | Quick reference guide (start here) |
| `requirements.txt` | Python dependencies |
| `venv/` | Pre-configured environment |
| `61400.pdf` | Example PDF for testing (22 pages) |
| `output/` | Example outputs from test run |

---

## Where to Start

1. **First time?** → Read `QUICKSTART.md`
2. **Need details?** → Read `README_SETUP.md`
3. **Want to extract?** → Run the command above
4. **Have questions?** → Check troubleshooting section in guides

---

## Example Results (61400.pdf)

```
Input:  61400.pdf (1.1 MB, 22 pages)
Output: 944 KB total
  ├── 22 markdown files (one per page)
  ├── 6 JPEG images (extracted from PDF)
  ├── Processing log with timing
  └── Complete in ~5 minutes
```

**Quality Metrics:**
- ✅ 100% page coverage (all 22 pages extracted)
- ✅ Publication-ready markdown formatting
- ✅ All figures captured as JPEGs
- ✅ Fully searchable
- ✅ Ready for institutional repository

---

## Key Features

✓ Accepts any PDF as command-line argument  
✓ 100% content extraction (text + figures)  
✓ Publication-quality markdown  
✓ Automatic figure extraction & embedding  
✓ Sequential processing (stable, reproducible)  
✓ Resume capability (handles interruptions)  
✓ Real-time progress tracking  
✓ Merged markdown file option  
✓ Detailed logging  
✓ Batch organization for scalability  

---

## System Requirements

- Python 3.10+
- 16GB RAM (8GB minimum)
- 10GB free disk space
- Virtual environment pre-configured

---

## Processing Performance

**22-page research paper (61400.pdf):**
- Time: 4.5 minutes
- Per-page: ~12 seconds
- Output: 944 KB
- Images: 6 extracted

**Large document (678 pages):**
- Time: 7-8 hours
- Per-page: ~30-40 seconds
- Output: 61 MB
- Images: 3,000+

---

## Common Commands

```bash
# Activate environment
source venv/bin/activate

# Extract PDF
python pdf_extraction_pipeline.py 61400.pdf

# Custom output directory
python pdf_extraction_pipeline.py 61400.pdf --output-dir ./publications

# Reduce batch size (for low memory)
python pdf_extraction_pipeline.py 61400.pdf --batch-size 5

# Resume interrupted processing
python pdf_extraction_pipeline.py 61400.pdf --resume

# Show help
python pdf_extraction_pipeline.py --help
```

---

## Output Structure

```
output/
├── 61400-extracted/
│   ├── batch_001/
│   │   ├── page_0001/
│   │   │   ├── page_0001.md           (markdown)
│   │   │   ├── _page_0_Picture_2.jpeg (image)
│   │   │   └── page_0001_meta.json    (metadata)
│   │   └── page_0020/
│   ├── batch_002/
│   │   ├── page_0021/
│   │   └── page_0022/
│   └── extraction.log
│
├── 61400-merged/
│   └── 61400-complete.md    (all 22 pages merged)
│
└── 61400-extraction.log     (processing log)
```

---

## Next Steps

1. **Test with example:**
   ```bash
   source venv/bin/activate
   python pdf_extraction_pipeline.py 61400.pdf
   ```

2. **Review output:**
   ```bash
   ls output/61400-extracted/
   head output/61400-merged/61400-complete.md
   ```

3. **Try your own PDF:**
   ```bash
   python pdf_extraction_pipeline.py your_research.pdf
   ```

4. **Integrate into workflow:**
   - Version control: `git add output/`
   - Full-text search: Use merged markdown
   - Archive: Zip the output folder

---

## For Institutions

This pipeline is designed for:
- Research paper digitization
- Dissertation archival
- Institutional repository publishing
- Full-text search indexing
- Long-term preservation

**Quality-first approach:** Prioritizes accurate, complete extraction over processing speed (ideal for research workflows).

---

## Support

**Getting Started:** See `QUICKSTART.md`  
**Technical Details:** See `README_SETUP.md`  
**Troubleshooting:** Check troubleshooting section in guides  

---

**Version:** 1.0  
**Status:** Production Ready  
**Last Updated:** June 21, 2026  
**Example PDF:** 61400.pdf (22 pages - Passive Acoustic Monitoring paper)
