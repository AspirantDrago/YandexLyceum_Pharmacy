from dataclasses import dataclass

from tabulate import tabulate


@dataclass
class SnippetBiz:
    address: str
    title: str
    availabilities: str
    distance: float | None = None

    @classmethod
    def from_api(cls, dct: dict) -> 'SnippetBiz':
        return SnippetBiz(
            address=dct['properties']['CompanyMetaData']['address'],
            title=dct['properties']['name'],
            availabilities=dct['properties']['CompanyMetaData']['Hours']['text'],
        )

    def __str__(self) -> str:
        return tabulate([
            ['Название:', self.title],
            ['Адрес:', self.address],
            ['Часы работы:', self.availabilities],
            ['Расстояние до:', f'{self.distance:.1f} м' if self.distance is not None else '-'],
        ], tablefmt='psql')
