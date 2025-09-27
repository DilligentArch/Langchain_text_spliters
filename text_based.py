from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


loader= PyPDFLoader('example.pdf')
doc=loader.load()
spliter=CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''
)
result=spliter.split_documents(doc)
print(result)