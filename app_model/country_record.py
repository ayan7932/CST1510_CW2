class CountryRecord:
    def __init__(self, country, continent, cases, deaths, population):
        self.country = country
        self.continent = continent
        self.cases = cases
        self.deaths = deaths
        self.population = population

    def fatality_rate(self):
        if self.cases <= 0:
            return 0.0
        return round((self.deaths / self.cases) * 100, 2)