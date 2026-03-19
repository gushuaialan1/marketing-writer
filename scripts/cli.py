#!/usr/bin/env python3
"""
Marketing Writer CLI - Main entry point
"""

import argparse
import os
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.strategist import run_strategist
from scripts.planner import run_planner
from scripts.writer import run_writer
from scripts.editor import run_editor
from scripts.critic import run_critic
from scripts.utils import init_project, create_campaign, list_campaigns, export_copy
from scripts.llm_client import ConfigManager

def main():
    parser = argparse.ArgumentParser(
        prog='marketing-writer',
        description='Multi-agent marketing copywriting assistant'
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # init
    init_parser = subparsers.add_parser('init', help='Initialize a new project')
    init_parser.add_argument('name', help='Project name')
    
    # config
    config_parser = subparsers.add_parser('config', help='Configure LLM settings')
    
    # campaign
    campaign_parser = subparsers.add_parser('campaign', help='Campaign management')
    campaign_subparsers = campaign_parser.add_subparsers(dest='campaign_cmd')
    
    create_parser = campaign_subparsers.add_parser('create', help='Create a new campaign')
    create_parser.add_argument('--product', required=True, help='Product name')
    create_parser.add_argument('--type', choices=['book', 'product', 'service'], required=True)
    create_parser.add_argument('--platform', default='wechat', help='Target platform')
    create_parser.add_argument('--words', type=int, default=1500, help='Target word count')
    
    list_parser = campaign_subparsers.add_parser('list', help='List all campaigns')
    
    # analyze
    analyze_parser = subparsers.add_parser('analyze', help='Run Strategist stage')
    analyze_parser.add_argument('--campaign', '-c', required=True, help='Campaign name')
    analyze_parser.add_argument('--input', '-i', help='Product info file path')
    
    # plan
    plan_parser = subparsers.add_parser('plan', help='Run Planner stage')
    plan_parser.add_argument('--campaign', '-c', required=True, help='Campaign name')
    plan_parser.add_argument('--framework', choices=['AIDA', 'PAS', 'Story', 'Listicle'], default='Story')
    plan_parser.add_argument('--hook-type', choices=['story', 'scene', 'data', 'question'], default='story')
    
    # write
    write_parser = subparsers.add_parser('write', help='Run Writer stage')
    write_parser.add_argument('--campaign', '-c', required=True, help='Campaign name')
    write_parser.add_argument('--context', help='Additional context for writing')
    
    # edit
    edit_parser = subparsers.add_parser('edit', help='Run Editor stage')
    edit_parser.add_argument('--campaign', '-c', required=True, help='Campaign name')
    
    # audit
    audit_parser = subparsers.add_parser('audit', help='Run Critic stage')
    audit_parser.add_argument('--campaign', '-c', required=True, help='Campaign name')
    audit_parser.add_argument('--fix', action='store_true', help='Auto-fix issues')
    
    # run
    run_parser = subparsers.add_parser('run', help='Run full pipeline')
    run_parser.add_argument('--campaign', '-c', required=True, help='Campaign name')
    
    # export
    export_parser = subparsers.add_parser('export', help='Export final copy')
    export_parser.add_argument('--campaign', '-c', required=True, help='Campaign name')
    export_parser.add_argument('--format', choices=['md', 'txt', 'html'], default='md')
    
    args = parser.parse_args()
    
    if args.command == 'init':
        init_project(args.name)
    elif args.command == 'config':
        ConfigManager.interactive_setup()
    elif args.command == 'campaign':
        if args.campaign_cmd == 'create':
            create_campaign(args.product, args.type, args.platform, args.words)
        elif args.campaign_cmd == 'list':
            list_campaigns()
    elif args.command == 'analyze':
        run_strategist(args.campaign, args.input)
    elif args.command == 'plan':
        run_planner(args.campaign, args.framework, args.hook_type)
    elif args.command == 'write':
        run_writer(args.campaign, args.context)
    elif args.command == 'edit':
        run_editor(args.campaign)
    elif args.command == 'audit':
        run_critic(args.campaign, args.fix)
    elif args.command == 'run':
        run_full_pipeline(args.campaign)
    elif args.command == 'export':
        export_copy(args.campaign, args.format)
    else:
        parser.print_help()

def run_full_pipeline(campaign_name):
    """Run all stages in sequence"""
    print(f"🚀 Running full pipeline for campaign: {campaign_name}\n")
    
    print("="*60)
    print("STAGE 1: Strategist (策略分析)")
    print("="*60)
    result = run_strategist(campaign_name)
    if not result:
        print("❌ Pipeline stopped at Strategist stage")
        return
    
    print("\n" + "="*60)
    print("STAGE 2: Planner (结构设计)")
    print("="*60)
    result = run_planner(campaign_name)
    if not result:
        print("❌ Pipeline stopped at Planner stage")
        return
    
    print("\n" + "="*60)
    print("STAGE 3: Writer (内容创作)")
    print("="*60)
    result = run_writer(campaign_name)
    if not result:
        print("❌ Pipeline stopped at Writer stage")
        return
    
    print("\n" + "="*60)
    print("STAGE 4: Editor (润色优化)")
    print("="*60)
    result = run_editor(campaign_name)
    if not result:
        print("❌ Pipeline stopped at Editor stage")
        return
    
    print("\n" + "="*60)
    print("STAGE 5: Critic (审核质检)")
    print("="*60)
    result = run_critic(campaign_name, auto_fix=False)
    if not result:
        print("❌ Pipeline stopped at Critic stage")
        return
    
    print("\n" + "="*60)
    print("✅ Pipeline complete!")
    print("="*60)
    print(f"Export with: marketing-writer export --campaign {campaign_name}")

if __name__ == '__main__':
    main()
