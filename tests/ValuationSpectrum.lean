import PGA.ValuationSpectrum

example : 2 < 5 := PGA.first_band_one_small 6 2 5 (by decide) (by decide) (by decide)
example : (5-1)+(25-1)*5 = (25: Int)*5-1 := PGA.cubic_unit_factor 25 5
example : (2*5*5*(5-1):Int)*25 - (2*5*5*(5-1))*(25-25*25)
    + 2*25*25*5*5*((25-1)*5) = 2*(25*5)*(25*5)*(25*5-1) :=
  PGA.cubic_grouped_composition 25 5
