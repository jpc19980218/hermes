#!/usr/bin/env python3
"""分析GitHub仓库的贡献者排名"""
import requests
import json

def get_contributors(repo):
    """获取仓库的贡献者列表"""
    url = f"https://api.github.com/repos/{repo}/contributors?per_page=100"
    headers = {
        "Accept": "application/vnd.github.v3+json"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
        return []

def main():
    repo = "NousResearch/hermes-agent"
    print(f"分析仓库: {repo}")
    print("=" * 60)
    
    contributors = get_contributors(repo)
    
    if contributors:
        print("贡献榜前20名:")
        print("=" * 60)
        print(f"{'排名':<5} {'贡献者':<20} {'贡献次数'}")
        print("=" * 60)
        
        for i, contributor in enumerate(contributors[:20], 1):
            login = contributor.get('login')
            contributions = contributor.get('contributions')
            print(f"{i:<5} {login:<20} {contributions}")
        
        print("=" * 60)
        print(f"总计 {len(contributors)} 位贡献者")
        
        # 查找 Eruditi 的排名
        eruditi_rank = None
        for i, contributor in enumerate(contributors, 1):
            if contributor.get('login') == 'Eruditi':
                eruditi_rank = i
                eruditi_contributions = contributor.get('contributions')
                break
        
        if eruditi_rank:
            print(f"\nEruditi 当前排名: {eruditi_rank}，贡献次数: {eruditi_contributions}")
            if eruditi_rank <= 5:
                print("✅ 已经进入前五名！")
            else:
                top5_contributions = contributors[4].get('contributions') if len(contributors) >=5 else 0
                print(f"进入前五名还需要: {max(0, top5_contributions - eruditi_contributions)} 次贡献")
        else:
            print("\nEruditi 尚未出现在贡献榜中")
            if len(contributors) >=5:
                top5_contributions = contributors[4].get('contributions')
                print(f"进入前五名需要至少: {top5_contributions} 次贡献")
    else:
        print("无法获取贡献者信息")

if __name__ == "__main__":
    main()
