from parser.parser_factory import parse_document


resume_text = parse_document(
    "data/resumes/ArunMathe_AI_Platform_Engineer.pdf" 
)

print("=" * 50)

print(resume_text)