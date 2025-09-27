from langchain.text_splitter import RecursiveCharacterTextSplitter
text=""" dsndj bfsdfsd fsmn f
mn dsfds mnfdf sdsnf dnsk fnds fnds nfkd nfd nskj fndsfdsf """

splitter=RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0
)
chunk=splitter.split_text(text)
print(chunk)