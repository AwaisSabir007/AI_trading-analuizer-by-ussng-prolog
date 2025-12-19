% ===============================
% FACTS
% ===============================

:- dynamic price/2.
:- dynamic rsi/2.
:- dynamic ema/2.

% ===============================
% SUPPORT & RESISTANCE
% ===============================

local_min(I) :-
    price(I, P),
    I1 is I - 1, price(I1, P1),
    I2 is I + 1, price(I2, P2),
    P < P1, P < P2.

local_max(I) :-
    price(I, P),
    I1 is I - 1, price(I1, P1),
    I2 is I + 1, price(I2, P2),
    P > P1, P > P2.

latest_support(S) :-
    local_min(I),
    \+ (local_min(J), J > I),
    price(I, S).

latest_resistance(R) :-
    local_max(I),
    \+ (local_max(J), J > I),
    price(I, R).

% ===============================
% TREND DETECTION (STRONG)
% ===============================

uptrend(I) :-
    I1 is I - 1, price(I1, P1),
    I2 is I - 2, price(I2, P2),
    I3 is I - 3, price(I3, P3),
    price(I, P),
    P > P1, P1 > P2, P2 > P3.

downtrend(I) :-
    I1 is I - 1, price(I1, P1),
    I2 is I - 2, price(I2, P2),
    I3 is I - 3, price(I3, P3),
    price(I, P),
    P < P1, P1 < P2, P2 < P3.

% ===============================
% BREAKOUT LOGIC (BUFFERED)
% ===============================

breakout_up(I) :-
    latest_resistance(R),
    price(I, P),
    P > R + 0.5.

breakout_down(I) :-
    latest_support(S),
    price(I, P),
    P < S - 0.5.

confirmed_breakout_up(I) :-
    I1 is I - 1,
    breakout_up(I),
    breakout_up(I1).

confirmed_breakout_down(I) :-
    I1 is I - 1,
    breakout_down(I),
    breakout_down(I1).

% ===============================
% INDICATOR CONFLUENCE
% ===============================

sr_rsi_buy(I) :-
    confirmed_breakout_up(I),
    uptrend(I),
    rsi(I, R),
    R > 50,
    R < 70.

sr_rsi_sell(I) :-
    confirmed_breakout_down(I),
    downtrend(I),
    rsi(I, R),
    R > 30,
    R < 50.

sr_ema_buy(I) :-
    confirmed_breakout_up(I),
    price(I, P),
    ema(I, E),
    P > E.

sr_ema_sell(I) :-
    confirmed_breakout_down(I),
    price(I, P),
    ema(I, E),
    P < E.

% ===============================
% FINAL SIGNALS (LOW NOISE)
% ===============================

signal(I, buy, "Strong BUY: SR + Trend + RSI + EMA") :-
    sr_rsi_buy(I),
    sr_ema_buy(I), !.

signal(I, sell, "Strong SELL: SR + Trend + RSI + EMA") :-
    sr_rsi_sell(I),
    sr_ema_sell(I), !.

signal(_, hold, "No high-quality setup").

% ===============================
% MAIN ENTRY POINT
% ===============================

signal_with_indicator(I, sr, S, R) :-
    signal(I, S, R).

signal_with_indicator(I, rsi, S, R) :-
    rsi_signal(I, S, R).

signal_with_indicator(I, ema, S, R) :-
    ema_signal(I, S, R).

% ===============================
% BASIC RSI SIGNAL (OPTIONAL)
% ===============================

rsi_signal(I, buy, "RSI oversold") :-
    rsi(I, R),
    R < 30, !.

rsi_signal(I, sell, "RSI overbought") :-
    rsi(I, R),
    R > 70, !.

rsi_signal(_, hold, "RSI neutral").

% ===============================
% BASIC EMA SIGNAL (OPTIONAL)
% ===============================

ema_signal(I, buy, "Price above EMA") :-
    price(I, P),
    ema(I, E),
    P > E, !.

ema_signal(I, sell, "Price below EMA") :-
    price(I, P),
    ema(I, E),
    P < E, !.

ema_signal(_, hold, "EMA neutral").