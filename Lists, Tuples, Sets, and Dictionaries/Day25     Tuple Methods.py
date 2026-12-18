#To change a tuple into a list to change it
countries = ("India", "China", "USA","Spain", "Italy", "Germany", "Canada", "Mexico", "Brazil", "England", "France", "Japan", "Sri Lanka", "Russia", "South Africa", "Egypt", "Australia", "New Zealand")
tuple_into_list = list(countries)
tuple_into_list.pop(6)
print(tuple_into_list)
#Making a new tuple by concanenting two tuples
countries_2 = ("Pakistan", "Maldives", "Afghanistan", "Bangladesh", "Nepal", "Bhutan", "USA")
total_countries = countries + countries_2
print(total_countries)
#Methods of a tuple:
#To count the number of occurences of a given object in a tuple
count_countries = total_countries.count("China")
print(count_countries)
#To show the index of the first occurences of the given object in a tuple
index_countries = countries.index("India")
print(index_countries)
print(type (total_countries))
