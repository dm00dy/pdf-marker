#!/usr/bin/env python3
"""
PDF to Markdown Extraction Pipeline

Converts research PDFs to publication-ready markdown using Marker's
vision-based layout analysis. Extracts all text, figures, and maintains
document structure for institutional repository publishing.

Usage:
    python pdf_extraction_pipeline.py input.pdf
    python pdf_extraction_pipeline.py input.pdf --output-dir ./publications
    python pdf_extraction_pipeline.py input.pdf --batch-size 25 --resume

Requirements:
    - Python 3.10+
    - marker-pdf installed (pip install marker-pdf)
    - 16GB RAM recommended
"""

import sys
import subprocess
import shutil
import argparse
from pathlib import Path
from datetime import datetime, timedelta
import time
import fitz  # PyMuPDF


class PDFExtractionPipeline:
    """Manages PDF extraction with Marker in sequential batches."""

    def __init__(self, pdf_path: Path, output_dir: Path, batch_size: int = 20):
        self.pdf_path = Path(pdf_path)
        self.output_dir = Path(output_dir)
        self.batch_size = batch_size
        self.marker_timeout = 3600  # 1 hour per batch

        # Derived paths
        self.pdf_name = self.pdf_path.stem
        self.working_dir = self.output_dir / f".{self.pdf_name}_working"
        self.pages_dir = self.working_dir / "pages"
        self.batches_output = self.output_dir / f"{self.pdf_name}-extracted"
        self.merged_dir = self.output_dir / f"{self.pdf_name}-merged"
        self.log_file = self.output_dir / f"{self.pdf_name}-extraction.log"

        # Validation
        if not self.pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {self.pdf_path}")

    def log(self, message: str, level: str = "INFO"):
        """Write message to log file and stdout."""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_msg = f"[{timestamp}] {level}: {message}"
        print(log_msg)

        self.log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(log_msg + "\n")

    def split_pdf(self) -> int:
        """Split PDF into individual page files."""
        self.log(f"Splitting PDF: {self.pdf_path.name}")

        self.pages_dir.mkdir(parents=True, exist_ok=True)

        # Check if already split
        existing_pages = list(self.pages_dir.glob("page_*.pdf"))
        if existing_pages:
            self.log(f"Found {len(existing_pages)} existing page files, skipping split", "INFO")
            return len(existing_pages)

        try:
            doc = fitz.open(self.pdf_path)
            num_pages = len(doc)
            self.log(f"Total pages: {num_pages}")

            for page_num in range(num_pages):
                out_doc = fitz.open()
                out_doc.insert_pdf(doc, from_page=page_num, to_page=page_num)

                output_file = self.pages_dir / f"page_{page_num+1:04d}.pdf"
                out_doc.save(output_file)
                out_doc.close()

                if (page_num + 1) % 100 == 0 or page_num == 0 or page_num == num_pages - 1:
                    self.log(f"  ✓ Split page {page_num + 1}/{num_pages}")

            doc.close()
            self.log(f"PDF split complete: {num_pages} pages", "INFO")
            return num_pages

        except Exception as e:
            self.log(f"Error splitting PDF: {e}", "ERROR")
            raise

    def get_completed_batches(self) -> set:
        """Return set of batch numbers that have output directories."""
        completed = set()
        if self.batches_output.exists():
            for batch_dir in self.batches_output.glob("batch_*"):
                try:
                    batch_num = int(batch_dir.name.split("_")[1])
                    completed.add(batch_num)
                except (ValueError, IndexError):
                    pass
        return completed

    def get_pages_in_batch(self, batch_num: int) -> list:
        """Get list of PDF files for a batch."""
        all_pages = sorted(self.pages_dir.glob("page_*.pdf"))
        start_idx = (batch_num - 1) * self.batch_size
        end_idx = min(start_idx + self.batch_size, len(all_pages))
        return all_pages[start_idx:end_idx]

    def process_batch(self, batch_num: int, page_files: list) -> dict:
        """Process a single batch with Marker."""
        batch_dir = self.working_dir / f"batch_{batch_num:03d}"
        batch_dir.mkdir(exist_ok=True, parents=True)

        try:
            # Copy pages to temp batch directory
            for page_file in page_files:
                shutil.copy(page_file, batch_dir / page_file.name)

            # Run Marker
            output_dir = self.batches_output / f"batch_{batch_num:03d}"
            cmd = [
                "marker",
                str(batch_dir),
                "--output_dir", str(output_dir),
                "--output_format", "markdown",
                "--workers", "1",
            ]

            start_time = time.time()
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=self.marker_timeout
            )
            elapsed = time.time() - start_time

            if result.returncode != 0:
                return {
                    "batch": batch_num,
                    "status": "failed",
                    "elapsed": elapsed,
                    "page_count": len(page_files),
                    "error": f"Marker exited with code {result.returncode}"
                }

            return {
                "batch": batch_num,
                "status": "success",
                "elapsed": elapsed,
                "page_count": len(page_files),
                "error": None
            }

        except subprocess.TimeoutExpired:
            return {
                "batch": batch_num,
                "status": "timeout",
                "elapsed": self.marker_timeout,
                "page_count": len(page_files),
                "error": f"Timeout after {self.marker_timeout}s"
            }

        except Exception as e:
            return {
                "batch": batch_num,
                "status": "error",
                "elapsed": 0,
                "page_count": len(page_files),
                "error": str(e)
            }

        finally:
            # Cleanup temp directory
            if batch_dir.exists():
                shutil.rmtree(batch_dir, ignore_errors=True)

    def process_all_batches(self, resume: bool = False) -> bool:
        """Process all batches sequentially."""
        num_pages = len(list(self.pages_dir.glob("page_*.pdf")))
        num_batches = (num_pages + self.batch_size - 1) // self.batch_size

        completed = self.get_completed_batches() if resume else set()
        start_batch = max(completed) + 1 if completed else 1
        remaining = num_batches - len(completed)

        # Report status
        self.log("="*80, "")
        self.log(f"PDF EXTRACTION PIPELINE: {self.pdf_name}", "")
        self.log("="*80, "")
        self.log(f"Total pages: {num_pages}")
        self.log(f"Batch size: {self.batch_size}")
        self.log(f"Total batches: {num_batches}")
        self.log(f"Completed: {len(completed)}")
        self.log(f"Remaining: {remaining}")
        self.log("="*80, "")

        if remaining == 0:
            self.log("All batches already completed!", "INFO")
            return True

        # Process batches
        failed_batches = []
        total_elapsed = 0

        for batch_num in range(start_batch, num_batches + 1):
            page_files = self.get_pages_in_batch(batch_num)

            status_msg = f"[{batch_num:2d}/{num_batches}] Processing {len(page_files):2d} pages..."
            print(status_msg, end=" ", flush=True)

            result = self.process_batch(batch_num, page_files)
            total_elapsed += result["elapsed"]

            if result["status"] == "success":
                secs_per_page = result["elapsed"] / result["page_count"]
                remaining_pages = (num_batches - batch_num) * self.batch_size
                remaining_secs = remaining_pages * secs_per_page
                eta_time = datetime.now() + timedelta(seconds=remaining_secs)

                status_line = f"✅ {result['elapsed']:.1f}s | ETA: {eta_time.strftime('%H:%M')}"
                print(status_line)
                self.log(status_line)
            else:
                error_msg = f"❌ {result['status'].upper()}: {result['error']}"
                print(error_msg)
                self.log(error_msg, "ERROR")
                failed_batches.append((batch_num, result['error']))

        # Final report
        self.log("="*80, "")
        self.log("PROCESSING COMPLETE", "")
        self.log("="*80, "")
        self.log(f"Total batches processed: {num_batches - start_batch + 1}")
        self.log(f"Total time elapsed: {total_elapsed/3600:.1f} hours")
        if num_batches - start_batch + 1 > 0:
            self.log(f"Average time per batch: {total_elapsed/(num_batches - start_batch + 1):.1f}s")

        if failed_batches:
            self.log(f"Failed batches: {len(failed_batches)}", "ERROR")
            for batch_num, error in failed_batches:
                self.log(f"  Batch {batch_num}: {error}", "ERROR")
            return False
        else:
            self.log("All batches processed successfully!", "INFO")
            return True

    def merge_pages(self) -> Path:
        """Merge all pages into single markdown file."""
        self.log("Merging pages into single markdown file...", "INFO")

        self.merged_dir.mkdir(parents=True, exist_ok=True)
        merged_file = self.merged_dir / f"{self.pdf_name}-complete.md"

        # Find all markdown files
        md_files = []
        for batch_dir in sorted(self.batches_output.glob("batch_*")):
            for page_dir in sorted(batch_dir.glob("page_*")):
                md_file = page_dir / f"{page_dir.name}.md"
                if md_file.exists():
                    md_files.append(md_file)

        self.log(f"Found {len(md_files)} markdown files to merge")

        # Merge files
        with open(merged_file, 'w', encoding='utf-8') as outfile:
            for i, md_file in enumerate(md_files, 1):
                with open(md_file, 'r', encoding='utf-8') as infile:
                    outfile.write(infile.read())

                # Add page break between pages
                if i < len(md_files):
                    outfile.write("\n\n---\n\n")

                if i % 100 == 0 or i == 1 or i == len(md_files):
                    self.log(f"  ✓ Merged page {i}/{len(md_files)}")

        size_mb = merged_file.stat().st_size / (1024 * 1024)
        line_count = sum(1 for _ in open(merged_file, encoding='utf-8'))

        self.log(f"Merged file: {merged_file}", "INFO")
        self.log(f"Size: {size_mb:.1f} MB, Lines: {line_count:,}", "INFO")

        return merged_file

    def cleanup_working_dir(self):
        """Remove temporary working directory."""
        if self.working_dir.exists():
            shutil.rmtree(self.working_dir, ignore_errors=True)
            self.log(f"Cleaned up working directory: {self.working_dir}", "INFO")

    def run(self, resume: bool = False, skip_merge: bool = False):
        """Execute full extraction pipeline."""
        try:
            self.log("Starting PDF extraction pipeline", "INFO")

            # Split PDF
            num_pages = self.split_pdf()

            # Process batches
            success = self.process_all_batches(resume=resume)

            if success and not skip_merge:
                # Merge pages
                merged_file = self.merge_pages()
                self.log(f"✅ Complete extraction available at: {merged_file}", "INFO")

            # Report output locations
            self.log("="*80, "")
            self.log("OUTPUT LOCATIONS", "")
            self.log("="*80, "")
            self.log(f"Batched output: {self.batches_output}")
            if not skip_merge:
                self.log(f"Merged markdown: {self.merged_dir}/{self.pdf_name}-complete.md")
            self.log(f"Log file: {self.log_file}")
            self.log("="*80, "")

            # Optional cleanup
            self.cleanup_working_dir()

            return success

        except Exception as e:
            self.log(f"Pipeline failed: {e}", "ERROR")
            return False


def main():
    parser = argparse.ArgumentParser(
        description="PDF to Markdown Extraction Pipeline",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python pdf_extraction_pipeline.py research.pdf
  python pdf_extraction_pipeline.py research.pdf --output-dir ./publications
  python pdf_extraction_pipeline.py research.pdf --batch-size 25 --resume
        """
    )

    parser.add_argument("pdf", help="Path to PDF file to extract")
    parser.add_argument(
        "--output-dir",
        default="output",
        help="Output directory for extracted content (default: output)"
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=20,
        help="Pages per batch (default: 20)"
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Resume from last completed batch"
    )
    parser.add_argument(
        "--skip-merge",
        action="store_true",
        help="Skip merging pages into single file"
    )

    args = parser.parse_args()

    # Validate inputs
    pdf_path = Path(args.pdf)
    output_dir = Path(args.output_dir)

    if not pdf_path.exists():
        print(f"Error: PDF not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Run pipeline
    pipeline = PDFExtractionPipeline(pdf_path, output_dir, args.batch_size)
    success = pipeline.run(resume=args.resume, skip_merge=args.skip_merge)

    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
