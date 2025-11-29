from fastapi import APIRouter
from ..schemas import AutocompleteRequest, AutocompleteResponse
router = APIRouter()

@router.post("/", response_model=AutocompleteResponse)
async def autocomplete(req: AutocompleteRequest):
    code = req.code or ""
    lang = (req.language or "").lower()
    cursor = max(0, min(len(code), req.cursorPosition))
    prefix = code[:cursor]
    last_word = ''
    for ch in reversed(prefix):
        if ch.isalnum() or ch == '_':
            last_word = ch + last_word
        else:
            break
    suggestion = ''
    if lang == 'python':
        if last_word == 'def':
            suggestion = ' def function_name(params):\n    pass'
        elif last_word.startswith('print'):
            suggestion = '("Hello")'
        elif prefix.strip().endswith(':'):
            suggestion = '\n    pass'
        else:
            suggestion = '# suggestion: try defining a function or printing something'
    else:
        suggestion = '// no suggestion for this language in mock'
    return AutocompleteResponse(suggestion=suggestion)
