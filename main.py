from langchain_community.document_loaders import DirectoryLoader,TextLoader,PyPDFLoader


# Loading Text Documents

txt_loader = DirectoryLoader(
    'Nexora_Company_Documents',
    glob='**/*.txt',
    loader_cls=TextLoader
)

txt_docs = txt_loader.load()

pdf_loader = DirectoryLoader(
    'Nexora_Company_Documents',
    glob='**/*.pdf',
    loader_cls=PyPDFLoader
)

pdf_docs = pdf_loader.load()
