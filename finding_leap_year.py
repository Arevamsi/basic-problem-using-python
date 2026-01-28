def checkyear(check):
    return(((year % 4 == 0) and (year % 100 != 0))or (year % 400 == 0))
year = int(input("Enter year:"))
if(checkyear(year)):
    print(f"your year {year} is an leap year")
else:
    print(f"your year {year} is not an leap year")