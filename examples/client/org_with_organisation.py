from concurrent.futures import ThreadPoolExecutor

from thehive4py import TheHiveApi

hive = TheHiveApi(url="https://thehive.example.com", apikey="h1v3b33")

# each client is bound to its own organisation and shares the connection pool
tenant_a = hive.with_organisation("tenant-a")
tenant_b = hive.with_organisation("tenant-b")

with ThreadPoolExecutor() as executor:
    cases_a = executor.submit(tenant_a.case.find)
    cases_b = executor.submit(tenant_b.case.find)
    print(len(cases_a.result()), len(cases_b.result()))
