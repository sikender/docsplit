from typing import List
from docsplit.models import Chunk


def fixed_length_chunk(
        text: str,
        size: int,
        overlap: int,
        source_name: str
) -> List[Chunk]:
    if overlap >= size:
        raise ValueError("Overlap must be smaller than chunk size.")

    chunks = []
    start = 0
    chunk_index = 0

    while start < len(text):
        end = start + size
        chunkText = text[start:end]

        chunks.append(Chunk(
            text=chunkText,
            index=chunk_index,
            metadata={
                "source": source_name,
                "start_char": start,
                "end_char": min(end, len(text)),
                "strategy": "fixed"
            }
        ))

        start += (size - overlap)
        chunk_index += 1

        if end >= len(text):
            break

    return chunks
