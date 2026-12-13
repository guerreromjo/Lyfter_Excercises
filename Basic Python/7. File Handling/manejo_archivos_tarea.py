def read_file(path):
    with open(path, 'r', encoding='utf-8') as file:
        return file.readlines()


def sort_file_lines(lines):
    lines.sort()
    return lines


def write_file(path, lines):
    with open(path, 'w', encoding='utf-8') as file:
        file.writelines(lines)


def read_and_create_file_by_lines(input_path, output_path):
    lines = read_file(input_path)
    sorted_lines = sort_file_lines(lines)
    write_file(output_path, sorted_lines)


read_and_create_file_by_lines('songs.txt', 'songs_sorted.txt')