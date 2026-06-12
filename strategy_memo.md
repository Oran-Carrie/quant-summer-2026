Strategy Memo - Pairs Mean Reversion

Between two stocks there can exist a Hooke's Law like relationship, stocks bound by
this band have a few different states. There is the natrual length which is the average
residual spread between them. There is the streched state which is when the residual spread
between them exceeds the mean. Once past a certain threshold say |z| > 2
there is a strong likelihood the band will pull the stocks back together just like
the force described in Hooke's Law. However there is the caveat that Hooke's Law is a 
linear approximation and pairs trading expresses the same behaviour. Past a certain threshold
the approximation doesn't hold and can no longer be described with the same rules and the metaphorical
band snaps.

ETF Choice

For the purposes of this project I will choose stocks with two types of tethers.
Mechanical(ETFs with overlapping holdings) and economic(Competitors) 
Sector ETFs: XLE, XLF, XLK, XLV, XLI, XLP, XLY, XLU, XLB, XLRE, XLC
Industry ETFs: XOP, KRE, SMH, XRT, IYT, GDX
Large cap natrual pairs:  KO/PEP, XOM/CVX, V/MA, HD/LOW, JPM/BAC
That's 27 instruments, all amoung the most liquid in the US market.
The universe is fixed as of this memo.

Pairs Selection

ETF pairs revert more reliably with smaller stretch; stock duos stretch further but snap more which will be etsed in backtesting.
Engle-Granger on daily closes, regress one leg on the other and test for stationarity.
I do not test all 351 paires as if I did at the 5% significance level then i would 
"find" 17 false positves. So before testing there must be a reason like for example:
overlapping sector to even test for a pair and then use the hypothesis testing to confirm it.
When using engle-Granger I need to find a balance between the window size and the stability
of the Hedge Ratio. Large window spans regime but the Hedge Ratio changes too much during that
window and vice versa. For now I will choose a 2 year window but I am flagging it for 
sensitivity analysis. 

The signal

Enter the trade at |z| > 2.0, exit at |z| < 0.5 (both provisional). 
Positioning: equal capital allocated to the long and short of the respective stocks.

