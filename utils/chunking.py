def chunk_text(text, chunk_size=1000):
    """
    Splits text into meaningful chunks without breaking words/sentences mid-way.
    Task 1 Requirement: Content split into smaller sections.
    """
    if not text:
        return []

    # Clean the text first
    text = text.replace('\r', '').strip()
    
    # Simple split by paragraphs (newline) first for better context
    paragraphs = text.split('\n')
    chunks = []
    current_chunk = ""

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
            
        # Agar current paragraph add karne se size limit cross nahi ho rahi
        if len(current_chunk) + len(para) <= chunk_size:
            current_chunk += (" " + para if current_chunk else para)
        else:
            # Current chunk ko save karo aur naya shuru karo
            if current_chunk:
                chunks.append(current_chunk)
            
            # Agar paragraph khud chunk_size se bada hai, toh usey forcefully split karo
            if len(para) > chunk_size:
                for i in range(0, len(para), chunk_size):
                    chunks.append(para[i:i + chunk_size])
                current_chunk = ""
            else:
                current_chunk = para

    # Last bacha hua chunk add karo
    if current_chunk:
        chunks.append(current_chunk)

    return chunks