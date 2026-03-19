#!/usr/bin/env python3
"""
Quick test script for Marketing Writer
Tests the full pipeline with a sample campaign
"""

import os
import sys
import tempfile
import shutil

# Add scripts to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))

from scripts.utils import init_project, create_campaign
from scripts.llm_client import ConfigManager, LLMConfig

def setup_test_env():
    """Set up test environment"""
    # Create temp directory
    test_dir = tempfile.mkdtemp(prefix='marketing-writer-test-')
    os.chdir(test_dir)
    print(f"📁 Test directory: {test_dir}")
    
    # Initialize project
    print("\n🚀 Initializing project...")
    init_project('test-project')
    os.chdir('test-project')
    
    return test_dir

def setup_mock_llm():
    """Set up mock LLM config for testing"""
    # Check if real LLM is configured
    config = ConfigManager.get_llm_config()
    if config:
        print(f"✅ Using configured LLM: {config.provider}")
        return True
    else:
        print("\n⚠️  No LLM configured. Please run: python scripts/cli.py config")
        print("\nFor testing, you can use:")
        print("  - OpenAI: https://api.openai.com/v1")
        print("  - Kimi: https://api.moonshot.cn/v1")
        print("  - Custom: your proxy endpoint")
        return False

def test_campaign_creation():
    """Test campaign creation"""
    print("\n📝 Creating test campaign...")
    create_campaign(
        product='《深度工作》书籍',
        type_='book',
        platform='wechat',
        words=1500
    )
    print("✅ Campaign created")

def test_pipeline():
    """Test full pipeline"""
    from scripts.strategist import run_strategist
    from scripts.planner import run_planner
    from scripts.writer import run_writer
    from scripts.editor import run_editor
    from scripts.critic import run_critic
    
    campaign = '深度工作'
    
    print("\n" + "="*60)
    print("Testing Stage 1: Strategist")
    print("="*60)
    result = run_strategist(campaign)
    if not result:
        print("❌ Stage 1 failed")
        return False
    
    print("\n" + "="*60)
    print("Testing Stage 2: Planner")
    print("="*60)
    result = run_planner(campaign, framework='Story', hook_type='story')
    if not result:
        print("❌ Stage 2 failed")
        return False
    
    print("\n" + "="*60)
    print("Testing Stage 3: Writer")
    print("="*60)
    result = run_writer(campaign, context='目标读者是25-35岁的职场人，工作繁忙但渴望提升效率')
    if not result:
        print("❌ Stage 3 failed")
        return False
    
    print("\n" + "="*60)
    print("Testing Stage 4: Editor")
    print("="*60)
    result = run_editor(campaign)
    if not result:
        print("❌ Stage 4 failed")
        return False
    
    print("\n" + "="*60)
    print("Testing Stage 5: Critic")
    print("="*60)
    result = run_critic(campaign)
    if not result:
        print("❌ Stage 5 failed")
        return False
    
    return True

def main():
    print("="*60)
    print("Marketing Writer - Quick Test")
    print("="*60)
    
    # Setup
    test_dir = setup_test_env()
    
    # Check LLM
    if not setup_mock_llm():
        print("\n❌ Cannot run test without LLM configuration")
        return 1
    
    # Create campaign
    test_campaign_creation()
    
    # Run pipeline
    success = test_pipeline()
    
    # Summary
    print("\n" + "="*60)
    if success:
        print("✅ All tests passed!")
        print(f"\nTest files are in: {test_dir}")
    else:
        print("❌ Some tests failed")
    print("="*60)
    
    return 0 if success else 1

if __name__ == '__main__':
    sys.exit(main())
