"""Verify RAG answers cite retrieved sources."""
import re


def check_citations(answer, source_ids):
    cited = re.findall(r'\[(\d+)\]', answer)
    valid = [c for c in cited if int(c) in source_ids]
    invalid = [c for c in cited if int(c) not in source_ids]
    return {'ok': bool(valid) and not invalid, 'cited': cited, 'invalid': invalid}


def main():
    print(check_citations('Paris is the capital [1].', {1, 2}))


if __name__ == '__main__':
    main()
