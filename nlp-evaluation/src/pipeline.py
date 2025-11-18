"""
Main pipeline for entity and relation extraction evaluation.
"""

import json
import os
from typing import Dict, List
from entity_extractor import EntityExtractor, Entity
from relation_extractor import RelationExtractor, Relation
from evaluator import Evaluator


class Pipeline:
    """Main pipeline for extraction and evaluation."""
    
    def __init__(self):
        """Initialize pipeline components."""
        self.entity_extractor = EntityExtractor()
        self.relation_extractor = RelationExtractor()
        self.evaluator = Evaluator(exact_match=False)
    
    def process_text(self, text: str) -> Dict:
        """
        Process text and extract entities and relations.
        
        Args:
            text: Input text to process
            
        Returns:
            Dictionary containing extracted entities and relations
        """
        # Extract entities
        entities = self.entity_extractor.extract(text)
        
        # Extract relations
        relations = self.relation_extractor.extract(text, entities)
        
        return {
            'entities': [e.to_dict() for e in entities],
            'relations': [r.to_dict() for r in relations],
            'metadata': {
                'text_length': len(text),
                'entity_count': len(entities),
                'relation_count': len(relations)
            }
        }
    
    def evaluate_predictions(
        self,
        predicted: Dict,
        ground_truth: Dict
    ) -> Dict:
        """
        Evaluate predictions against ground truth.
        
        Args:
            predicted: Predicted entities and relations
            ground_truth: Ground truth annotations
            
        Returns:
            Evaluation report
        """
        # Convert dictionaries back to objects
        pred_entities = [
            Entity(**e) for e in predicted.get('entities', [])
        ]
        gt_entities = [
            Entity(**e) for e in ground_truth.get('entities', [])
        ]
        
        # Evaluate entities
        entity_metrics = self.evaluator.evaluate_entities(
            pred_entities, gt_entities
        )
        entity_type_metrics = self.evaluator.evaluate_by_type(
            pred_entities, gt_entities
        )
        
        # Evaluate relations if present
        if 'relations' in predicted and 'relations' in ground_truth:
            pred_relations = [
                Relation(
                    subject=Entity(**r['subject']),
                    predicate=r['predicate'],
                    object=Entity(**r['object']),
                    confidence=r.get('confidence', 1.0),
                    context=r.get('context', '')
                )
                for r in predicted['relations']
            ]
            gt_relations = [
                Relation(
                    subject=Entity(**r['subject']),
                    predicate=r['predicate'],
                    object=Entity(**r['object']),
                    confidence=r.get('confidence', 1.0),
                    context=r.get('context', '')
                )
                for r in ground_truth['relations']
            ]
            
            relation_metrics = self.evaluator.evaluate_relations(
                pred_relations, gt_relations
            )
        else:
            # Create empty metrics if no relations
            from evaluator import EvaluationMetrics
            relation_metrics = EvaluationMetrics(
                precision=0.0, recall=0.0, f1_score=0.0,
                true_positives=0, false_positives=0, false_negatives=0
            )
        
        # Generate report
        report = self.evaluator.generate_report(
            entity_metrics, relation_metrics, entity_type_metrics
        )
        
        return report
    
    def run_batch_evaluation(
        self,
        test_data: List[Dict],
        output_dir: str = 'reports'
    ) -> Dict:
        """
        Run evaluation on batch of test samples.
        
        Args:
            test_data: List of test samples with 'text' and 'ground_truth'
            output_dir: Directory to save reports
            
        Returns:
            Aggregated evaluation results
        """
        os.makedirs(output_dir, exist_ok=True)
        
        all_results = []
        
        for i, sample in enumerate(test_data):
            text = sample['text']
            ground_truth = sample['ground_truth']
            
            # Process text
            predictions = self.process_text(text)
            
            # Evaluate
            results = self.evaluate_predictions(predictions, ground_truth)
            
            # Add sample info
            results['sample_id'] = i
            all_results.append(results)
        
        # Aggregate results
        aggregated = self._aggregate_results(all_results)
        
        # Save results
        report_path = os.path.join(output_dir, 'evaluation_report.json')
        with open(report_path, 'w', encoding='utf-8') as f:
            json.dump(aggregated, f, indent=2, ensure_ascii=False)
        
        return aggregated
    
    def _aggregate_results(self, results: List[Dict]) -> Dict:
        """Aggregate multiple evaluation results."""
        if not results:
            return {}
        
        # Calculate averages
        avg_entity_f1 = sum(r['overall']['entities']['f1_score'] for r in results) / len(results)
        avg_relation_f1 = sum(r['overall']['relations']['f1_score'] for r in results) / len(results)
        avg_entity_precision = sum(r['overall']['entities']['precision'] for r in results) / len(results)
        avg_entity_recall = sum(r['overall']['entities']['recall'] for r in results) / len(results)
        avg_relation_precision = sum(r['overall']['relations']['precision'] for r in results) / len(results)
        avg_relation_recall = sum(r['overall']['relations']['recall'] for r in results) / len(results)
        
        aggregated = {
            'num_samples': len(results),
            'aggregated_metrics': {
                'entities': {
                    'f1_score': avg_entity_f1,
                    'precision': avg_entity_precision,
                    'recall': avg_entity_recall
                },
                'relations': {
                    'f1_score': avg_relation_f1,
                    'precision': avg_relation_precision,
                    'recall': avg_relation_recall
                }
            },
            'individual_results': results
        }
        
        return aggregated


def main():
    """Main entry point for pipeline."""
    pipeline = Pipeline()
    
    # Example text
    sample_text = """
    Dr. John Smith works for Tech Corp. in San Francisco, CA. 
    He can be reached at john.smith@techcorp.com or 415-555-0123.
    Tech Corp. was founded in 1995 and is located at 94102.
    The company website is https://www.techcorp.com.
    """
    
    # Process text
    results = pipeline.process_text(sample_text)
    
    # Print results
    print("=" * 80)
    print("ENTITY AND RELATION EXTRACTION RESULTS")
    print("=" * 80)
    print(f"\nText: {sample_text.strip()}\n")
    
    print(f"\nExtracted {len(results['entities'])} entities:")
    print("-" * 80)
    for entity in results['entities']:
        print(f"  {entity['type']:12} | {entity['text']:30} | Confidence: {entity['confidence']:.2f}")
    
    print(f"\nExtracted {len(results['relations'])} relations:")
    print("-" * 80)
    for relation in results['relations']:
        print(f"  {relation['subject']['text']} --[{relation['predicate']}]--> {relation['object']['text']}")
        print(f"    Confidence: {relation['confidence']:.2f}")
    
    print("\n" + "=" * 80)


if __name__ == '__main__':
    main()
