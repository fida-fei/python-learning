pieces = ['Carnival Overture', 'Song to the Moon', 'Silent Woods']

pieces.append('Slavonic Dance No. 8')
pieces.insert(3, 'Slavonic Dance No. 1')
extra_pieces = ['Serenade for Strings', 'Cello Concerto in B Minor']
pieces.extend(extra_pieces)
pieces.remove('Song to the Moon')
removed_piece = pieces.pop()

pieces[1] = 'Romance for Violin'
print(pieces)


def find_piece(piece, program):
    if piece in program:
        return f'{piece} is piece number {program.index(piece) + 1}.'
    return f'{piece} is not in the program.'


half = len(pieces) // 2
before_intermission = pieces[:half]
after_intermission = pieces[half:]

opening, *middle, closing = pieces
print(opening)
print(middle)
print(closing)

printed_program = pieces
pieces.append('Humoresque No. 7')
print(printed_program)
