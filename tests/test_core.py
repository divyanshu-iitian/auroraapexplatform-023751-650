import unittest
from core.engine import project_processor, code_analyzer
from core.models import Project, CodeBlock

class TestProjectProcessor(unittest.TestCase):
    def test_process_project(self):
        project_data = {
            'name': 'TestProject',
            'description': 'A test project for code analysis',
            'code_blocks': ['def hello():\n    return "Hello, World!"']
        }
        project = Project(**project_data)
        result = project_processor.process_project(project)
        self.assertIsNotNone(result)
        self.assertIn('analysis_report', result)
        self.assertIn('recommendations', result)

class TestCodeAnalyzer(unittest.TestCase):
    def test_analyze_code(self):
        code_block = CodeBlock('def hello():\n    return "Hello, World!"')
        analysis_result = code_analyzer.analyze_code(code_block)
        self.assertIsNotNone(analysis_result)
        self.assertIn('complexity', analysis_result)
        self.assertIn('issues', analysis_result)

if __name__ == '__main__':
    unittest.main()