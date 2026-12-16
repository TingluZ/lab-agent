-- Test data for the Lab Appointment System (labs + equipments).
-- Run against the `lab_agent` database. Tables must already exist
-- (start uvicorn once so Base.metadata.create_all creates them).

-- OPTIONAL RESET: removes ALL existing labs and equipments, including ones
-- created in the UI. Equipments first, because they reference labs.
-- Uncomment only if you want a clean slate or get "Duplicate entry" errors.
-- DELETE FROM equipments;
-- DELETE FROM labs;

INSERT INTO labs (id, name, description, img, location, capacity, open_time, close_time, status, create_time, update_time) VALUES
(1, 'Computer Lab',             'General programming and coursework lab',   NULL, 'Science Building 101', 40, '08:00', '20:00', 1, NOW(), NOW()),
(2, 'Electronics Lab',          'Circuit design and measurement experiments', NULL, 'Science Building 102', 24, '08:00', '18:00', 1, NOW(), NOW()),
(3, 'Physics Lab',              'Optics and mechanics experiments',         NULL, 'Science Building 201', 30, '08:00', '18:00', 1, NOW(), NOW()),
(4, 'Chemistry Lab',            'Chemistry experiments and sample analysis', NULL, 'Science Building 301', 20, '08:00', '18:00', 1, NOW(), NOW()),
(5, 'Biology Lab',              'Cell biology and microbiology experiments', NULL, 'Science Building 302', 20, '08:00', '18:00', 1, NOW(), NOW()),
(6, 'Artificial Intelligence Lab', 'Model training and data annotation',    NULL, 'Science Building 401', 30, '08:00', '18:00', 1, NOW(), NOW()),
(7, 'Robotics Lab',             'Robot arms, SLAM and edge computing',      NULL, 'Science Building 402', 20, '09:00', '17:00', 1, NOW(), NOW()),
(8, 'Software Engineering Lab', 'Team projects and defence presentations',  NULL, 'Science Building 501', 40, '08:00', '20:00', 0, NOW(), NOW());

INSERT INTO equipments (id, lab_id, name, description, img, spec, quantity, status, create_time, update_time) VALUES
(1,  1, 'RTX 4090',            'Deep learning training GPU',     NULL, '24 GB VRAM',            2,  1, NOW(), NOW()),
(2,  1, 'Development PC',      'Student programming stations',   NULL, 'i7 / 32 GB / 1 TB SSD', 20, 1, NOW(), NOW()),
(3,  1, 'Projector',           'Lecture demonstrations',         NULL, '1080P',                 1,  1, NOW(), NOW()),
(4,  1, 'Gigabit Switch',      'Lab networking',                 NULL, '24 ports',              1,  1, NOW(), NOW()),

(5,  2, 'Oscilloscope',        'Circuit waveform observation',   NULL, '100 MHz, 2 channels',   8,  1, NOW(), NOW()),
(6,  2, 'Signal Generator',    'Signal source experiments',      NULL, 'DDS 60 MHz',            6,  1, NOW(), NOW()),
(7,  2, 'Digital Multimeter',  'Electronic measurement',         NULL, '4.5 digits',            10, 0, NOW(), NOW()),
(8,  2, 'DC Power Supply',     'Circuit power',                  NULL, '30 V / 5 A',            8,  1, NOW(), NOW()),

(9,  3, 'Optical Bench',       'Geometric optics experiments',   NULL, '1.2 m vibration-isolated', 4, 1, NOW(), NOW()),
(10, 3, 'He-Ne Laser',         'Interference and diffraction',   NULL, '632.8 nm',              2,  1, NOW(), NOW()),
(11, 3, 'Mechanics Track',     'Newton''s laws experiments',     NULL, 'Air track 1.5 m',       3,  1, NOW(), NOW()),
(12, 3, 'Spectrometer',        'Spectrum measurement',           NULL, '0.1 degree precision',  4,  1, NOW(), NOW()),

(13, 4, 'Analytical Balance',  'Reagent weighing',               NULL, '0.1 mg',                6,  1, NOW(), NOW()),
(14, 4, 'Centrifuge',          'Sample separation',              NULL, '4000 rpm',              2,  1, NOW(), NOW()),
(15, 4, 'Fume Hood',           'Organic chemistry experiments',  NULL, '1.5 m',                 3,  1, NOW(), NOW()),
(16, 4, 'pH Meter',            'Solution acidity',               NULL, '0.01 pH',               4,  1, NOW(), NOW()),

(17, 5, 'Microscope',          'Cell observation',               NULL, '1000x optical',         10, 1, NOW(), NOW()),
(18, 5, 'Incubator',           'Culture growth',                 NULL, 'Room temp to 60 C',     2,  1, NOW(), NOW()),
(19, 5, 'Pipette',             'Micro-volume sampling',          NULL, '0.5-10 uL',             20, 1, NOW(), NOW()),
(20, 5, 'PCR Machine',         'Gene amplification',             NULL, '96 wells',              1,  0, NOW(), NOW()),

(21, 6, 'GPU Training Server', 'Large model fine-tuning',        NULL, '2 x RTX 4090 / 128 GB', 1,  1, NOW(), NOW()),
(22, 6, 'RTX 4090 Card',       'Deep learning training GPU',     NULL, '24 GB VRAM',            4,  1, NOW(), NOW()),
(23, 6, 'Depth Camera',        'Vision data collection',         NULL, 'RealSense D435i',       3,  1, NOW(), NOW()),
(24, 6, 'Annotation Workstation', 'Dataset annotation',          NULL, 'i9 / 64 GB',            6,  1, NOW(), NOW()),

(25, 7, 'UR5 Robot Arm',       'Industrial arm teaching',        NULL, '5 kg payload',          2,  1, NOW(), NOW()),
(26, 7, 'Livox Lidar',         'SLAM mapping',                   NULL, 'Mid-360',               3,  1, NOW(), NOW()),
(27, 7, 'RealSense Camera',    'Vision-based grasping',          NULL, 'D435i',                 4,  1, NOW(), NOW()),
(28, 7, 'Jetson Orin',         'Edge computing',                 NULL, '32 GB',                 4,  1, NOW(), NOW()),

(29, 8, 'Project PC',          'Team project work',              NULL, 'i7 / 32 GB / 1 TB SSD', 40, 1, NOW(), NOW()),
(30, 8, 'Monitor',             'Dual-screen development',        NULL, '27 inch 2K',            40, 1, NOW(), NOW()),
(31, 8, 'Presentation Projector', 'Defence presentations',       NULL, '1080P',                 2,  1, NOW(), NOW()),
(32, 8, 'Code Server',         'Git and CI',                     NULL, '8 cores / 32 GB',       1,  1, NOW(), NOW());
