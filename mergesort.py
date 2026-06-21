import matplotlib.pyplot as plt

def merge_sort(merge_list):
    """Sortiert eine übergebene Liste mit dem Mergesort-Algorithmus.

    Die originale Liste wird dabei direkt verändert.
    """
    # Prüfen ob die Länge der Liste größer 1 ist
    if len(merge_list) > 1: 
        # Listen in der Mitte teilen
        mid = len(merge_list) // 2
        left = merge_list[:mid]
        right = merge_list[mid:]

        # Rekursiver Aufruf für beide Hälften
        merge_sort(left)
        merge_sort(right)

        # Index für Durchlaufen der Hälften der Hauptliste
        left_idx = 0
        right_idx = 0
        idx = 0

        # Die Hälften zusammen mergen
        while left_idx < len(left) and right_idx < len(right):
            if left[left_idx] <= right[right_idx]:
                merge_list[idx] = left[left_idx]
                left_idx += 1
            else:
                merge_list[idx] = right[right_idx]
                right_idx += 1
            idx += 1

        # Falls noch Elemente in der linken Hälfte übrig sind
        while left_idx < len(left):
            merge_list[idx] = left[left_idx]
            left_idx += 1
            idx += 1

        # Falls noch Elemente in der rechten Hälfte übrig sind
        while right_idx < len(right):
            merge_list[idx] = right[right_idx]
            right_idx += 1
            idx += 1

# Hauptprogramm: Code wird nur ausgeführt wenn Datei direkt gestartet wird
if __name__ == "__main__":

    # Testdaten
    my_list = [54, 26, 93, 17, 77, 31, 44, 55, 20]
    x = range(len(my_list)) # Zahlenreihe von 0 bis Länge der Liste

    # Plot vor der Sortierung
    plt.plot(x, my_list)
    plt.show()

    # Merge-Algorithmus ausführen
    merge_sort(my_list)
    x = range(len(my_list)) # diese Zeile könnte man entferen, weil Länge der Liste ändert sich nicht

    # Plot nach der Sortierung
    plt.plot(x, my_list)
    plt.show()
