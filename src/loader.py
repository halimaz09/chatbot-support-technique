from pathlib import Path
import re
from typing import Any


def _split_markdown_sections(content: str) -> list[tuple[str, str]]:
    """Découpe un texte Markdown en paires (titre_section, contenu)."""
    lines = content.splitlines()
    sections: list[tuple[str, str]] = []
    current_title = "Introduction"
    current_lines: list[str] = []

    for line in lines:
        heading_match = re.match(r"^(#{1,3})\s+(.+)$", line.strip())
        if heading_match:
            body = "\n".join(current_lines).strip()
            if body:
                sections.append((current_title, body))
            current_title = heading_match.group(2).strip()
            current_lines = []
        else:
            current_lines.append(line)

    tail = "\n".join(current_lines).strip()
    if tail:
        sections.append((current_title, tail))

    return sections


def _chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    """Découpe un texte long en chunks avec chevauchement (overlap)."""
    if len(text) <= chunk_size:
        return [text]

    chunks: list[str] = []
    start = 0
    text_len = len(text)

    while start < text_len:
        end = min(start + chunk_size, text_len)
        if end < text_len:
            split_at = text.rfind("\n", start, end)
            if split_at <= start + int(chunk_size * 0.5):
                split_at = text.rfind(" ", start, end)
            if split_at > start:
                end = split_at

        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)

        if end >= text_len:
            break
        start = max(end - overlap, start + 1)

    return chunks


def load_and_chunk_docs(
    data_dir: str = "data",
    chunk_size: int = 700,
    overlap: int = 120,
) -> list[dict[str, Any]]:
    """Charge les fichiers .md depuis data_dir et retourne des chunks avec métadonnées."""
    base_path = Path(data_dir)
    if not base_path.exists():
        raise FileNotFoundError(f"Data directory not found: {data_dir}")

    md_files = sorted(base_path.glob("*.md"))
    all_chunks: list[dict[str, Any]] = []

    for md_file in md_files:
        raw_text = md_file.read_text(encoding="utf-8")
        sections = _split_markdown_sections(raw_text)
        file_chunk_idx = 0

        for section_title, section_body in sections:
            pieces = _chunk_text(section_body, chunk_size=chunk_size, overlap=overlap)
            for piece in pieces:
                all_chunks.append(
                    {
                        "id": f"{md_file.name}::chunk_{file_chunk_idx}",
                        "text": piece,
                        "metadata": {
                            "source": md_file.name,
                            "section": section_title,
                            "chunk_index": file_chunk_idx,
                        },
                    }
                )
                file_chunk_idx += 1

    return all_chunks
