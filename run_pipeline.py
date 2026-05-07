import config
from generators.title_generator import generate_titles
from generators.subtitle_generator import generate_subtitle
from generators.topic_cluster import assign_cluster
from generators.description_generator import generate_description
from generators.image_generator import generate_image
from generators.board_mapper import map_to_board
from exporters.csv_exporter import export


def main():
    config.ensure_dirs()

    titles = generate_titles(config.PINS_TO_GENERATE)
    rows = []

    for i, title in enumerate(titles):
        subtitle = generate_subtitle(title)
        cluster = assign_cluster(title)
        board = map_to_board(title, subtitle)

        desc = generate_description(title)
        img_path, template = generate_image(
            title=title,
            subtitle=subtitle,
            idx=i
        )

        rows.append([
            title,
            subtitle,
            desc,
            img_path,
            config.PRODUCT_LINK,
            board,
            cluster,
            template
        ])

    export(rows)


if __name__ == "__main__":
    main()
