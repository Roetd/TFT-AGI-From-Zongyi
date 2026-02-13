import argparse
import pandas as pd
import os

def load_strategy_data(server="CN", version="13.5"):
    """加载分服/分版本的策略数据"""
    data_path = os.path.join("..", "..", "数据分析", "processed", f"match_{server}_{version}.csv")
    if not os.path.exists(data_path):
        # 如果标准化数据不存在，使用示例数据
        sample_data = {
            "rank": ["Gold", "Gold", "Diamond", "Diamond"],
            "round": ["4-1", "4-1", "4-1", "4-1"],
            "team": ["Ahri", "Yone", "Ahri", "Yone"],
            "core_hero": ["Ahri", "Yone", "Ahri", "Yone"],
            "equipment": ["Blue Buff, Morellonomicon, Rabadon's Deathcap", "Giant Slayer, Blade of the Ruined King, Infinity Edge", "Blue Buff, Morellonomicon, Rabadon's Deathcap", "Giant Slayer, Blade of the Ruined King, Infinity Edge"],
            "win_rate": [0.65, 0.62, 0.71, 0.68]
        }
        return pd.DataFrame(sample_data)
    return pd.read_csv(data_path)

def generate_strategy(rank, round_num, team):
    """生成对应分段/回合/阵容的策略"""
    data = load_strategy_data()
    # 筛选对应的数据
    strategy = data[(data["rank"] == rank) & (data["round"] == round_num) & (data["team"] == team)]
    if strategy.empty:
        # 如果没有对应数据，返回默认策略
        return {
            "team": team,
            "rank": rank,
            "round": round_num,
            "core_hero": team,
            "equipment": "Recommended items for this team",
            "win_rate": "N/A"
        }
    win_rate = strategy["win_rate"].mean()
    return {
        "team": team,
        "rank": rank,
        "round": round_num,
        "core_hero": strategy["core_hero"].iloc[0],
        "equipment": strategy["equipment"].iloc[0],
        "win_rate": f"{win_rate:.2%}"
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TFT-AGI Pro: Auto Strategy Generator")
    parser.add_argument("--rank", type=str, required=True, help="Rank (Gold/Diamond/Challenger)")
    parser.add_argument("--round", type=str, required=True, help="Round (4-1/5-1)")
    parser.add_argument("--team", type=str, required=True, help="Team (Ahri/Yone/LeeSin)")
    args = parser.parse_args()
    
    result = generate_strategy(args.rank, args.round, args.team)
    print("=== TFT AI Strategy ===")
    for k, v in result.items():
        print(f"{k}: {v}")
