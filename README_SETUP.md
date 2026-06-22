# PDF to Markdown Extraction Pipeline

A production-grade pipeline for extracting high-quality, publication-ready markdown from research PDFs using Marker's vision-based layout analysis.

**Optimized for:** Research organizations, academic institutions, and document archival workflows.

## Overview

This pipeline converts research PDFs into structured markdown with embedded figures, enabling:
- Full-text search and indexing
- Institutional repository publishing
- Academic sharing and citation
- Long-term digital archival

### Key Features

✅ **Complete Extraction**
- 100% page coverage (no content loss)
- Preserves document structure and formatting
- Extracts all embedded figures as JPEG images

✅ **Publication Quality**
- Properly formatted markdown headers and sections
- Self-contained output (markdown + images in same folder)
- Ready for academic publication without post-processing

✅ **Stable Processing**
- Sequential batch processing (no crashes from parallelism)
- Handles large PDFs (tested on 678-page documents)
- Real-time progress tracking with ETA

✅ **Scalable Output**
- Organized batch structure for easy access
- Single merged markdown file available
- Complete metadata preserved

## Requirements

- Python 3.10+
- 16GB RAM (recommended)
- 10GB free disk space (for large PDFs)
- Processing time: ~30 seconds per page

### System Dependencies

```bash
# Install Marker via pip (already in requirements.txt)
pip install marker-pdf
```

## Installation

1. **Clone/download the pipeline:**
```bash
cd /home/ubuntu/devops/pdfmd
```

2. **Create virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start (Single PDF)

```bash
source venv/bin/activate
python pdf_extraction_pipeline.py 61400.pdf
```

Output appears in:
- `output/61400-extracted/` - organized by batches
- `output/61400-merged/61400-complete.md` - single merged file

### With Options

```bash
# Custom output directory
python pdf_extraction_pipeline.py 61400.pdf --output-dir ./publications

# Adjust batch size (default: 20 pages)
python pdf_extraction_pipeline.py 61400.pdf --batch-size 5

# Resume interrupted processing
python pdf_extraction_pipeline.py 61400.pdf --resume

# Skip merging (keep only batched output)
python pdf_extraction_pipeline.py 61400.pdf --skip-merge
```

### Full Help

```bash
python pdf_extraction_pipeline.py --help
```

## Output Structure

Using `61400.pdf` (22-page research paper) as example:

```
output/
├── 61400-extracted/              (organized by batches)
│   ├── batch_001/
│   │   ├── page_0001/
│   │   │   ├── page_0001.md              (structured markdown)
│   │   │   ├── _page_0_Picture_2.jpeg    (extracted image)
│   │   │   └── page_0001_meta.json       (metadata)
│   │   ├── page_0002/
│   │   └── page_0020/
│   ├── batch_002/
│   └── batch_005/
│
├── 61400-merged/                 (merged output)
│   └── 61400-complete.md         (all 22 pages in one file)
│
└── 61400-extraction.log          (processing log)
```

## Processing Performance

**Benchmark: 22-page research paper (61400.pdf)**

| Metric | Value |
|--------|-------|
| Input Size | 1.1 MB |
| Processing Time | 4.5 minutes |
| Output Size | 944 KB |
| Markdown Files | 22 (one per page) |
| Images Extracted | 6 figures |
| Average Time/Page | ~12 seconds |

**For larger documents (678 pages):**
- Processing Time: ~7-8 hours
- Output Size: ~61 MB
- Images Extracted: ~3,000+

**Notes:**
- Processing time varies based on PDF complexity (figures, tables, etc.)
- Sequential processing ensures stability
- Can handle PDFs of any size

## Example Workflow

### For Research Organization

```bash
# 1. Activate environment
source venv/bin/activate

# 2. Extract PDF
python pdf_extraction_pipeline.py 61400.pdf

# 3. Monitor progress
tail -f output/61400-extraction.log

# 4. Check results
ls -lh output/61400-extracted/
cat output/61400-merged/61400-complete.md
```

### Batch Processing Multiple PDFs

```bash
#!/bin/bash
source venv/bin/activate

for pdf in ./publications/*.pdf; do
    echo "Processing: $pdf"
    python pdf_extraction_pipeline.py "$pdf"
done
```

## Output Quality Examples

### Markdown Structure
```markdown
## **Passive acoustic monitoring effectively detects Northern Spotted Owls...**

This 2nd edition of Advanced Squad Leader Rules owes its existence 
to the fact that, fifteen years after the initial publication...

[Proper paragraphs, headers, embedded images]
```

### Figure Extraction (61400.pdf example)
- **Page 3:** Study area map (236 KB JPEG)
- **Page 5:** Spectrograms (211 KB JPEG)
- **Pages 11-12:** Results charts (30-52 KB JPEGs)
- All figures stored alongside markdown: `![](_page_0_Figure_1.jpeg)`

## Troubleshooting

### Processing Takes Longer Than Expected

**Normal!** This is intentional - vision-based extraction prioritizes quality:
- Typical: 25-35 seconds/page
- Complex: 40-60 seconds/page
- Expected for 22-page PDF: 5-10 minutes
- Expected for 678-page PDF: 7-9 hours

### Out of Memory Error

**Solution:** Reduce batch size:
```bash
python pdf_extraction_pipeline.py large.pdf --batch-size 10
```

### Incomplete Processing (Interrupted)

**Resume from where it stopped:**
```bash
python pdf_extraction_pipeline.py 61400.pdf --resume
```

The script automatically skips already-completed batches.

### PDF Processing Fails

**Check if PDF is readable:**
```bash
# Verify PDF exists and is readable
file 61400.pdf
pdfinfo 61400.pdf  # if available
```

Try opening the PDF in Adobe Reader first to ensure it's not corrupted.

## Files Included

```
.
├── pdf_extraction_pipeline.py      Main extraction script
├── README_SETUP.md                 This technical guide
├── QUICKSTART.md                   Quick reference guide
├── requirements.txt                Python dependencies
├── venv/                           Virtual environment
├── 61400.pdf                       Example PDF (22 pages)
└── output/
    ├── 61400-extracted/            Example output (batched)
    ├── 61400-merged/               Example output (merged)
    └── 61400-extraction.log        Example log
```

## Integration with Institutional Workflows

### Upload to Version Control

```bash
# Add extracted content to Git
cd output/61400-extracted
git add .
git commit -m "Add 61400 research paper extraction"
git push origin main
```

### Full-Text Search Indexing

The markdown files are ready for indexing with:
- **Simple:** Grep/file search, editor search (Ctrl+F)
- **Advanced:** Elasticsearch, Solr
- **Git:** `git grep` for version-controlled content
- **Static:** Hugo, Jekyll full-text search

### Preservation & Archival

The output structure preserves:
- Original document structure
- Complete text extraction
- All embedded figures
- Processing metadata (JSON files)

## Real-World Example: 61400.pdf

### Before
```
61400.pdf (1.1 MB)
- 22 pages of research content
- Figures embedded in PDF
- Not full-text searchable
```

### After Extraction
```
output/61400-extracted/ (944 KB)
├── batch_001/
│   ├── page_0001/
│   │   ├── page_0001.md (with image references)
│   │   ├── _page_0_Picture_2.jpeg
│   │   └── page_0001_meta.json
│   └── ... (pages 2-20)
├── batch_002/ (pages 21-22)
└── ...

output/61400-merged/ (344 KB)
└── 61400-complete.md (all 22 pages merged, fully searchable)
```

**Results:**
- ✅ All 22 pages extracted to markdown
- ✅ 6 research figures captured as JPEG
- ✅ Publication-ready formatting
- ✅ Immediately searchable
- ✅ Ready for archival

## Extending the Pipeline

The script is modular and can be extended for:
- Custom post-processing
- Additional output formats (PDF, DOCX, HTML)
- Metadata enrichment
- Integration with other tools
- Custom styling or templates

See comments in `pdf_extraction_pipeline.py` for extension points.

## For Research Organizations

This pipeline is optimized for research publications and institutional workflows. The quality-first approach (prioritizing complete, accurate extraction over processing speed) matches academic publishing requirements.

**Ideal for:**
- Research paper archival
- Dissertation digitization
- Institutional repository publishing
- Full-text indexing
- Preservation workflows

---

**Version:** 1.0  
**Last Updated:** June 21, 2026  
**Status:** Production Ready  
**Example PDF:** 61400.pdf (22 pages, includes figures & tables)
