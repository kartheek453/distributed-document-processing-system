import time
from .models import Document

def process_document(document_id):
    document = Document.objects.get(id=document_id)

    document.status = 'processing'
    document.save()

    time.sleep(5)

    words = document.content.split()

    summary = ' '.join(words[:20])

    keywords = list(set(words[:10]))

    document.summary = summary
    document.keywords = ', '.join(keywords)

    document.word_count = len(words)

    document.character_count = len(document.content)

    document.sentence_count = document.content.count('.')

    document.status = 'completed'

    document.save()