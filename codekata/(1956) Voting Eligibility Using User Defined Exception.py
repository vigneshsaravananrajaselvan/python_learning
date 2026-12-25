class AgeNotEligibleException(Exception):
  pass
try:
  if int(input()) < 18:
    raise AgeNotEligibleException
  print("Eligible for Voting")
except AgeNotEligibleException:
  print("Not Eligible for Voting")
