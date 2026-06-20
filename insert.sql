INSERT INTO disease(name, description, treatment)
VALUES
('Early Blight',
 'Fungal disease causing brown concentric spots on leaves.',
 'Apply fungicide and remove infected leaves'),

('Late Blight',
 'Disease causing dark lesions and rapid leaf decay.',
 'Apply approved fungicide and improve air circulation'),

('Leaf Mold',
 'Disease causing yellow spots and mold growth.',
 'Reduce humidity and apply fungicide');

 INSERT INTO symptom(symptom_name)
VALUES
('yellow_leaves'),
('brown_spots'),
('dark_lesions'),
('high_humidity'),
('leaf_mold');

INSERT INTO symptom(symptom_name)
VALUES
('yellow_leaves'),
('brown_spots'),
('dark_lesions'),
('high_humidity'),
('leaf_mold');

INSERT INTO consultation(
    diagnosis,
    consultation_date
)
VALUES
(
    'Early Blight',
    CURRENT_TIMESTAMP
);