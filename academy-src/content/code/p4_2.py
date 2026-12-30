# Is −2.2 a lot? Let us act as if each other state had made the law, one after the other. None of them has.
def effect(s, T=T, B=B, A=A): o = T.drop(s); return (T.loc[s, A].mean() - T.loc[s, B].mean()) - (o[A].mean().mean() - o[B].mean().mean())
E = pd.Series({s: effect(s) for s in T.index}).sort_values(); print("the most negative ones, and the most positive ones:\n"); print("  ", "   ".join(f"{s} {v:+.1f}" for s, v in E.iloc[:5].items())); print("  ", "   ".join(f"{s} {v:+.1f}" for s, v in E.iloc[-4:].items()))
print(f"\nCalifornia is number {list(E.index).index('California') + 1} of {len(E)} from below. {int((E.abs() >= abs(E['California']) - 1e-12).sum())} of {len(E)} are at least as far from zero")
two = lambda S: (S.loc["California", A].mean() - S.loc["California", B].mean()) - (S.drop("California")[A].mean(axis=1) - S.drop("California")[B].mean(axis=1)).median(); print(f"against the middle state in place of the mean: {two(T):+.2f}")
print(f"without Michigan, where it rose by {T.loc['Michigan', A].mean() - T.loc['Michigan', B].mean():.0f} points: {effect('California', T.drop('Michigan')):+.2f}")
print(f"\nbefore the law, quarter 1 to quarter 3:  California {ca[3] - ca[1]:+.1f}, the others {m[3] - m[1]:+.1f}")
