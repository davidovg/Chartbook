#%%
from xbbg import blp
import pandas as pd
import matplotlib.pyplot as plt

#%%
start = '2000-01-01'

# Fetch each ticker separately to get clean data
spx = blp.bdh(
    tickers=['SPX Index'],
    flds=['EARN_YLD'],
    start_date=start
)
usgg = blp.bdh(
    tickers=['USGG10YR Index'],
    flds=['QUOTE_ASK'],
    start_date=start
)

#%%
# Organize and rename columns
spx_earn_yield = spx.iloc[:, 0]
us10y_yield = usgg.iloc[:, 0]

# Combine into a single DataFrame
erp = pd.DataFrame({
    'spx_earn_yield': spx_earn_yield,
    'us10y_yield': us10y_yield
})

# Calculate equity risk premium
erp['equity_risk_premium'] = erp['spx_earn_yield'] - erp['us10y_yield']

print("Shape:", erp.shape)
print("Columns:", erp.columns.tolist())
print(erp.head())

# %%
plt.figure(figsize=(18,6))
plt.plot(erp['equity_risk_premium'], label='Equity Risk Premium')
plt.axhline(0)
plt.title('Equity Risk Premium (S&P 500 Earnings Yield - US 10Y)')
plt.legend()
plt.show()
# %%


#%%
# Fetch Buffett Indicator components separately
market_cap_data = blp.bdh(
    tickers=['SPX Index'],
    flds=['CUR_MKT_CAP',],
    start_date=start
)

gdp_data = blp.bdh(
    tickers=['GDP CUR$ Index'],
    flds=['PX_LAST'],
    start_date=start
)

#%%
# Organize and combine
market_cap = market_cap_data.iloc[:, 0].rename('market_cap')
gdp = gdp_data.iloc[:, 0].rename('gdp')

# Ensure datetime indexes
market_cap.index = pd.to_datetime(market_cap.index)
gdp.index = pd.to_datetime(gdp.index)

# Resample both series to quarter-end using last available observation
market_cap_q = market_cap.resample('Q').last()
gdp_q = gdp.resample('Q').last()

# Align to common quarter-ends (inner join) and drop any missing values
buffett = pd.concat([market_cap_q, gdp_q], axis=1, join='inner')
buffett.columns = ['market_cap', 'gdp']
buffett = buffett.dropna()
# Calculate Buffett Indicator
buffett['buffett_indicator'] = buffett['market_cap'] / buffett['gdp']

print("Buffett Indicator - Shape:", buffett.shape)
print("Columns:", buffett.columns.tolist())
print(buffett.head())

 # %%
plt.figure(figsize=(18,6))
plt.plot(buffett['buffett_indicator'], label='Buffett Indicator')
plt.axhline(1000)
plt.title('Buffett Indicator (S&P 500 Mkt Cap / GDP)')
plt.legend()
plt.show()
# %%

#######  S&P500 vs Gold 
spx_data_price = blp.bdh(
    tickers=['SPX Index'],
    flds=['PX_LAST'],
    start_date=start
)

# Fetch Gold data 
gold_data = blp.bdh(
    tickers=['XAU BGN Curncy'],
    flds=['PX_LAST'],
    start_date=start
)


#%%
# Organize and rename columns
spx_price = spx_data_price.iloc[:, 0]
gold = gold_data.iloc[:, 0]

# Combine into a single DataFrame
spx_gold = pd.DataFrame({
    'spx_price': spx_price,
    'gold_price': gold
})

# Calculate equity risk premium
spx_gold['SPY_in_Gold'] = spx_gold['spx_price'] / spx_gold['gold_price']

print("Shape:", spx_gold.shape)
print("Columns:", spx_gold.columns.tolist())
print(spx_gold.head())

# %%
plt.figure(figsize=(18,6))
plt.plot(spx_gold['SPY_in_Gold'], label='S&P 500 Price in Gold')
plt.axhline(0)
plt.title('S&P 500 Price in Gold')
plt.legend()
plt.show()

# %%
def normalize(x):
    return (x - x.min()) / (x.max() - x.min())

plt.figure(figsize=(18,6))
plt.plot(normalize(spx_gold['spx_price']), label='S&P 500')
plt.plot(normalize(spx_gold['gold_price']), label='Gold')
plt.legend()
plt.title('Normalized S&P 500 vs Gold')
plt.show()
# %%

#######  S&P500 vs Bitcoin
spx_btc = blp.bdh(
    tickers=['SPX Index', 'BTCUSD Curncy'],
    flds=['PX_LAST'],
    start_date='2014-01-01'  # BTC reliable from here
)

spx_btc.columns = ['spx', 'btc']
spx_btc['spx_to_btc'] = normalize(spx_btc['spx']) / normalize(spx_btc['btc'])

plt.figure(figsize=(18,6))
plt.plot(spx_btc.loc[spx_btc.index[-2300]:spx_btc.index[-1],'spx_to_btc'], label='S&P 500 / Bitcoin')
plt.title('S&P 500 vs Bitcoin')
plt.legend()
plt.show()

######################
##### Carry trade risk
#%%

start = '2000-01-01'

df = blp.bdh(
    tickers=['USGG10YR Index', 'GJGB10 Index', 'USDJPY Curncy'],
    flds=['YLD_YTM_MID', 'PX_LAST'],
    start_date=start
)

df.columns = ['us10y', 'jpy10y', 'usdjpy']
df = df.dropna()

# %%
df['yield_spread'] = df['us10y'] - df['jpy10y']
fig, ax1 = plt.subplots(figsize=(18, 8))
ax2 = ax1.twinx()

ax1.plot(df['yield_spread'], label='US–JP 10Y Yield Spread', color='black')
ax2.plot(df['usdjpy'], label='USD/JPY', color='green')

ax1.set_ylabel('Yield Spread (%)')
ax2.set_ylabel('USD/JPY')

ax1.set_title('Carry Trade Risk: US–Japan 10Y Spread vs USD/JPY')

# combined legend
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc='upper left')

plt.show()
# %%
def normalize(x):
    return (x - x.min()) / (x.max() - x.min())

plt.figure(figsize=(18, 6))
plt.plot(normalize(df['yield_spread']), label='US–JP 10Y Spread (norm)')
plt.plot(normalize(df['usdjpy']), label='USD/JPY (norm)')
plt.legend()
plt.title('Normalized Carry Trade Signal')
plt.show()


# %%
df['carry_risk'] = (df['yield_spread'].diff() < 4) & (df['usdjpy'].diff() < -3.5)

plt.figure(figsize=(18, 6))
#plt.plot(df['usdjpy'], label='USD/JPY')
plt.plot(df['yield_spread'], label='US/JPY yield_spread')
plt.scatter(
    df.index[df['carry_risk']],
    #df['usdjpy'][df['carry_risk']],
    df['yield_spread'][df['carry_risk']],
    color='red',
    label='Carry Risk Events',
    s=500
)
plt.legend()
plt.title('USD/JPY with Carry-Unwind Signals')
plt.show()

# %%
