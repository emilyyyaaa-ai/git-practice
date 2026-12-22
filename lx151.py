def pending(events):
    borrowed = []
    err = 0
    for book,act in events:
        if act == "out":
            if book in borrowed:
                err += 1
            else:
                borrowed.append(book)
        else:
            if book in borrowed:
                borrowed.remove(book)
            else:
                err += 1
    return (err,borrowed)
