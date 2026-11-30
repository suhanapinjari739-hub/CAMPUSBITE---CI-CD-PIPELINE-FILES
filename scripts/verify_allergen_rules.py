import sys

ALLERGY_TERMS = {
    'peanut': ['peanut', 'satay'],
    'nut': ['peanut', 'satay', 'cashew', 'almond', 'walnut'],
}


def flags(note, allergy):
    return any(term in note.lower() for term in ALLERGY_TERMS[allergy])


checks = [
    flags('Extra satay sauce', 'peanut'),
    flags('Almond slices on top', 'nut'),
    not flags('Plain steamed rice', 'nut'),
]

if all(checks):
    print('ALLERGEN RULES PASSED')
else:
    print('ALLERGEN RULES FAILED')
    sys.exit(1)
