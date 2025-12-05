import discord
from discord.ext import commands
import random
import os # Import os for potential environment variable usage (recommended for tokens)

# --- 1. DATA DEFINITION: EXAM_DATA ---
EXAM_DATA = {
    "Hematology Prelim Lecture": [
        {
            "question": "The most abundant cells in the bloodstream, which contain hemoglobin, are:",
            "options": ["Leukocytes (White blood cells)", "Thrombocytes (Platelets)", "Erythrocytes (Red blood cells)", "Lymphocytes"],
            "answer": "Erythrocytes (Red blood cells)"
        },
        {
            "question": "The process of developing from erythropoietic bone marrow cells to mature red blood cells takes approximately:",
            "options": ["1 day", "7 days", "30 days", "120 days"],
            "answer": "7 days"
        },
        {
            "question": "The final stage of red blood cell maturation requires two important vitamins, which are:",
            "options": ["Vitamin C and Vitamin D", "Vitamin A and Vitamin E", "Vitamin B12 and Folic acid", "Thiamine and Riboflavin"],
            "answer": "Vitamin B12 and Folic acid"
        },
        {
            "question": "The primary stimulus for producing red blood cells is:",
            "options": ["Increased blood pressure", "Hypoxia (low oxygen state)", "Low carbon dioxide levels", "High iron levels"],
            "answer": "Hypoxia (low oxygen state)"
        },
        {
            "question": "The hormone primarily produced by the kidneys that triggers the production of new red blood cells is:",
            "options": ["Adrenaline", "Insulin", "Erythropoietin", "Aldosterone"],
            "answer": "Erythropoietin"
        },
        {
            "question": "The average life span of a normal red blood cell is approximately:",
            "options": ["30 days", "60 days", "120 days", "180 days"],
            "answer": "120 days"
        },
        {
            "question": "The primary site where most red blood cells self-destruct is the:",
            "options": ["Bone marrow", "Liver", "Spleen", "Kidney"],
            "answer": "Spleen"
        },
        {
            "question": "Once a red blood cell ruptures, the released hemoglobin is processed by macrophages, particularly in the spleen, bone marrow, and which other liver cells?",
            "options": ["Hepatocytes", "Renal cells", "Kupffer cells", "Beta cells"],
            "answer": "Kupffer cells"
        },
        {
            "question": "The iron released from hemoglobin breakdown is carried back to the bone marrow by which protein to be reused?",
            "options": ["Bilirubin", "Albumin", "Transferrin", "Ferritin"],
            "answer": "Transferrin"
        },
        {
            "question": "The remaining porphyrin portion of the hemoglobin molecule is converted to this by macrophages:",
            "options": ["Globin", "Bilirubin", "Ferritin", "Transferrin"],
            "answer": "Bilirubin"
        },
        {
            "question": "The liver cells (hepatocytes) take up bilirubin, conjugate it, and release it in the:",
            "options": ["Urine", "Lymph", "Bile", "Plasma"],
            "answer": "Bile"
        },
        {
            "question": "The characteristic shape of a red blood cell is:",
            "options": ["Spherical", "Elliptical", "Biconcave", "Crescent"],
            "answer": "Biconcave"
        },
        {
            "question": "The biconcave shape of the RBC provides a greater surface area for:",
            "options": ["Maintaining cell volume", "Exchange of gases", "Synthesis of DNA", "Maintaining cell membrane pliability"],
            "answer": "Exchange of gases"
        },
        {
            "question": "What contractile protein maintains the shape and flexibility of the red blood cell membrane?",
            "options": ["Actin", "Myosin", "Spectrin", "Albumin"],
            "answer": "Spectrin"
        },
        {
            "question": "What is the approximate diameter of a normal red blood cell?",
            "options": ["3 micrometers (µm)", "5 micrometers (µm)", "7.2 micrometers (µm)", "10 micrometers (µm)"],
            "answer": "7.2 micrometers (µm)"
        },
        {
            "question": "What is the approximate normal Red Blood Cell count for adult males (in million/cu mm of blood)?",
            "options": ["2.5 - 4.0", "4.5 - 6.0", "6.7 - 8.0", "1.0 - 2.5"],
            "answer": "4.5 - 6.0"
        },
        {
            "question": "What percentage of the red blood cell's composition is Hemoglobin?",
            "options": ["2.5%", "35%", "62.5%", "90%"],
            "answer": "35%"
        },
        {
            "question": "What is the primary function of Red Blood Cells related to oxygen and carbon dioxide transport?",
            "options": ["Acid Base balance", "Maintain viscosity", "Respiratory", "Pigment function"],
            "answer": "Respiratory"
        },
        {
            "question": "What insoluble protein found in the RBC acts as a reducing agent and prevents damage to hemoglobin?",
            "options": ["Carbonic anhydrase", "Catalase", "Glutathion", "Spectrin"],
            "answer": "Glutathion"
        },
        {
            "question": "What is the term for the breakdown of RBC and the liberation of hemoglobin?",
            "options": ["Fragility", "Hemolysis", "Crenation", "Poikilocytosis"],
            "answer": "Hemolysis"
        },
        {
            "question": "Susceptibility of an RBC to hemolysis or tendency to break easily is called:",
            "options": ["Hemolysis", "Fragility", "Osmotic fragility", "Mechanical fragility"],
            "answer": "Fragility"
        },
        {
            "question": "Hemolysis that occurs due to exposure to hypotonic saline is classified as:",
            "options": ["Mechanical fragility", "Osmotic fragility", "Chemical fragility", "Pathologic fragility"],
            "answer": "Osmotic fragility"
        },
        {
            "question": "Which of the following is a physiologic cause of a decrease in Red Blood Cell count?",
            "options": ["High altitude", "Exercise", "Pregnancy", "High temperature"],
            "answer": "Pregnancy"
        },
        {
            "question": "An increase in the Red Blood Cell count due to a pathological condition is known as:",
            "options": ["Anaemia", "Polycythemia", "Leukocytosis", "Thrombocytosis"],
            "answer": "Polycythemia"
        },
        {
            "question": "What variation in RBC shape describes cells that shrink in a hypertonic solution?",
            "options": ["Spherocytosis", "Elliptocytosis", "Crenation", "Poikilocytosis"],
            "answer": "Crenation"
        },
        {
            "question": "Which variation in RBC shape results in a globular form, often seen in hypotonic conditions?",
            "options": ["Spherocytosis", "Sickle cell", "Crenation", "Elliptocytosis"],
            "answer": "Spherocytosis"
        },
        {
            "question": "What term describes RBCs that have a crescent or sickle shape?",
            "options": ["Poikilocytosis", "Spherocytosis", "Elliptocytosis", "Sickle cell"],
            "answer": "Sickle cell"
        },
        {
            "question": "The pathological condition characterized by cells of different sizes is called:",
            "options": ["Microcytosis", "Macrocytosis", "Anisocytes", "Poikilocytosis"],
            "answer": "Anisocytes"
        },
        {
            "question": "The term for smaller-than-normal red blood cells is:",
            "options": ["Macrophages", "Microcytes", "Anisocytes", "Poikilocytes"],
            "answer": "Microcytes"
        },
        {
            "question": "What general term is used to describe an unusual shape such as flask or hammer-shaped RBCs?",
            "options": ["Elliptocytosis", "Spherocytosis", "Poikilocytosis", "Anisocytosis"],
            "answer": "Poikilocytosis"
        },
        {
            "question": "Hemoglobin is a conjugated protein that serves as the vehicle for the transportation of oxygen ($O_2$) and what other gas?",
            "options": ["Nitrogen ($N_2$)", "Hydrogen ($H_2$)", "Carbon dioxide ($CO_2$)", "Methane ($CH_4$)"],
            "answer": "Carbon dioxide ($CO_2$)"
        },
        {
            "question": "When fully saturated, how much oxygen ($O_2$) can each gram of hemoglobin hold?",
            "options": ["0.5 mL", "1.0 mL", "1.34 mL", "2.0 mL"],
            "answer": "1.34 mL"
        },
        {
            "question": "A molecule of hemoglobin consists of two pairs of polypeptide chains (globins) and how many prosthetic heme groups?",
            "options": ["Two", "Three", "Four", "One"],
            "answer": "Four"
        },
        {
            "question": "Each heme group in a hemoglobin molecule contains one atom of which type of iron?",
            "options": ["Ferric iron ($Fe^{3+}$)", "Ferrous iron ($Fe^{2+}$)", "Cuprous iron ($Cu^{1+}$)", "Zinc ($Zn^{2+}$)"],
            "answer": "Ferrous iron ($Fe^{2+}$)"
        },
        {
            "question": "A deficiency in what element is a must for hemoglobin synthesis and can result in anemia?",
            "options": ["Copper", "Sodium", "Iron", "Calcium"],
            "answer": "Iron"
        },
        {
            "question": "Hemoglobin levels in adult females typically range from:",
            "options": ["10-14 g/dL", "13-17 g/dL", "12-16 g/dL", "16-23 g/dL"],
            "answer": "12-16 g/dL"
        },
        {
            "question": "Which abnormal hemoglobin is formed when the oxyhemoglobin (ferrous iron) is oxidized to ferric iron?",
            "options": ["Carboxyhemoglobin", "Sulfhemoglobin", "Hemiglobin (Methemoglobin)", "Cyanmethemoglobin"],
            "answer": "Hemiglobin (Methemoglobin)"
        },
        {
            "question": "Hemiglobinemia (Methemoglobinemia) can be classified as acquired, often due to drugs and chemicals that directly oxidize $HbO_2$ to Hemiglobin (Hi). Examples include nitrites, nitrates, and:",
            "options": ["Vitamin C", "Glucuronic acid", "Quinolones", "Transferrin"],
            "answer": "Quinolones"
        },
        {
            "question": "Hemoglobin has an affinity for Carbon Monoxide (CO) that is approximately how many times greater than its affinity for Oxygen ($O_2$)?",
            "options": ["50 times", "100 times", "210 times", "500 times"],
            "answer": "210 times"
        },
        {
            "question": "What hemoglobin variant, formed during oxidative hemolysis, incorporates sulfur into the heme rings, resulting in a green hemochrome?",
            "options": ["Methemoglobin", "Carboxyhemoglobin", "Sulfhemoglobin", "Cyanmethemoglobin"],
            "answer": "Sulfhemoglobin"
        },
        {
            "question": "The final, irreversible step in the oxidation of hemoglobin often leads to the denaturation and precipitation of Hb as:",
            "options": ["Porphyrin", "Heinz bodies", "Ferritin", "Biliverdin"],
            "answer": "Heinz bodies"
        },
        {
            "question": "Which hemoglobin derivative is measured by the Drabkin's solution method, and measures all forms of hemoglobin except Sulfohemoglobin?",
            "options": ["Oxyhemoglobin", "Acid Hematin", "Cyanmethemoglobin (HiCN)", "Carboxyhemoglobin"],
            "answer": "Cyanmethemoglobin (HiCN)"
        },
        {
            "question": "The chemical components of Drabkin's solution include Potassium Ferricyanide, Dihydrogen Potassium Phosphate, Distilled water, and:",
            "options": ["Sodium Chloride", "Potassium Chloride", "Potassium Cyanide", "Sodium Bicarbonate"],
            "answer": "Potassium Cyanide"
        },
        {
            "question": "In the modified Drabkin's reagent, what component is used instead of sodium bicarbonate to shorten the conversion time to three minutes?",
            "options": ["Potassium ferricyanide", "Potassium cyanide", "Potassium phosphate", "Ammonium hydroxide"],
            "answer": "Potassium phosphate"
        },
        {
            "question": "What method of Hemoglobin determination uses copper sulfate solution with a specific gravity of 1.053, which is equivalent to 12.5 gm% hemoglobin?",
            "options": ["Oxyhemoglobin method", "Sahli's method", "Gravitational method (CUSO4 method)", "Gasometric Method"],
            "answer": "Gravitational method (CUSO4 method)"
        },
        {
            "question": "Bilirubin is a greenish-yellow pigment that is the major end product of the degradation of what molecule?",
            "options": ["Globin", "Albumin", "Hemoglobin", "Transferrin"],
            "answer": "Hemoglobin"
        },
        {
            "question": "The principal sites of heme catabolism (bilirubin formation) are the spleen and the:",
            "options": ["Kidney", "Bone marrow", "Liver", "Lymph nodes"],
            "answer": "Liver"
        },
        {
            "question": "In the macrophage, the heme ring is opened to yield free iron and a straight chain of four pyrrole nuclei. The first substance formed from this chain is:",
            "options": ["Free bilirubin", "Conjugated bilirubin", "Biliverdin", "Urobilinogen"],
            "answer": "Biliverdin"
        },
        {
            "question": "The enzyme that converts biliverdin (a water-soluble green pigment) to bilirubin (a water-insoluble yellow pigment) is:",
            "options": ["Heme oxygenase", "UDP glucuronyl transferase", "Biliverdin reductase", "Glucokinase"],
            "answer": "Biliverdin reductase"
        },
        {
            "question": "The conversion of heme to biliverdin is catalyzed by the microsomal heme oxygenase, using $O_2$ and what cofactor?",
            "options": ["ATP", "NADP", "NADPH", "FAD"],
            "answer": "NADPH"
        },
        {
            "question": "Bilirubin transported in the blood to the liver, carried by plasma albumin, is termed:",
            "options": ["Direct bilirubin", "Conjugated bilirubin", "Indirect or unconjugated bilirubin", "Bilirubin glucuronide"],
            "answer": "Indirect or unconjugated bilirubin"
        },
        {
            "question": "Certain drugs, such as salicylates and sulfonamides, can displace bilirubin from albumin, which can lead to neural damage in infants. This form of bilirubin is:",
            "options": ["Conjugated bilirubin", "Unconjugated bilirubin", "Biliverdin", "Urobilinogen"],
            "answer": "Unconjugated bilirubin"
        },
        {
            "question": "In the liver, unconjugated bilirubin is conjugated with approximately 80% of what acid to form bilirubin glucuronide?",
            "options": ["Sulfuric acid", "Glucuronic acid", "Hydrochloric acid", "Acetic acid"],
            "answer": "Glucuronic acid"
        },
        {
            "question": "The enzyme responsible for conjugating bilirubin with glucuronic acid in the hepatocyte is:",
            "options": ["Heme oxygenase", "Bilirubin reductase", "UDP glucuronyl transferase", "Glucuronidase"],
            "answer": "UDP glucuronyl transferase"
        },
        {
            "question": "Bilirubin-diglucuronide, formed in the liver, is also termed:",
            "options": ["Indirect bilirubin", "Free bilirubin", "Direct or conjugated bilirubin", "Hemobilirubin"],
            "answer": "Direct or conjugated bilirubin"
        },
        {
            "question": "The active transport process by which conjugated bilirubin is excreted from the hepatocytes into the bile canaliculi is considered the:",
            "options": ["Uptake step", "Conjugation step", "Rate limiting step in bilirubin metabolism", "Catabolism step"],
            "answer": "Rate limiting step in bilirubin metabolism"
        },
        {
            "question": "What happens to conjugated bilirubin when it reaches the intestine?",
            "options": ["It is directly absorbed into the systemic blood.", "It is converted by intestinal bacteria to urobilinogen.", "It is converted back to heme.", "It is stored in the liver."],
            "answer": "It is converted by intestinal bacteria to urobilinogen."
        },
        {
            "question": "Most urobilinogen is oxidized in the colon to a brown pigment called urobilin (stercobilin), which is excreted in feces, giving feces its color. What is the fate of some absorbed urobilinogen from the gut?",
            "options": ["Excreted by the kidneys in urine.", "Re-excreted by the liver in bile (enterohepatic circulation).", "Converted to transferrin.", "Degraded to amino acids."],
            "answer": "Re-excreted by the liver in bile (enterohepatic circulation)."
        },
        {
            "question": "What is the normal plasma bilirubin level (in mg/dL)?",
            "options": ["<5 mg/dL", "<1 mg/dL", "10 - 15 mg/dL", "1 - 2 mg/dL"],
            "answer": "<1 mg/dL"
        },
        {
            "question": "Which form of bilirubin is water-insoluble and cannot be excreted in the urine?",
            "options": ["Conjugated bilirubin (Direct)", "Unconjugated bilirubin (Indirect)", "Biliverdin", "Urobilin"],
            "answer": "Unconjugated bilirubin (Indirect)"
        },
        {
            "question": "A pathological condition where bilirubin is present in the urine (Bilirubinuria) is due to an increase in which form of bilirubin?",
            "options": ["Unconjugated bilirubin", "Unconjugated and Conjugated bilirubin", "Conjugated bilirubin", "Hemoglobin"],
            "answer": "Conjugated bilirubin"
        },
        {
            "question": "An increase in plasma bilirubin level of more than 1 mg/dL is termed:",
            "options": ["Anemia", "Polycythemia", "Hypobilirubinemia", "Hyperbilirubinemia"],
            "answer": "Hyperbilirubinemia"
        },
        {
            "question": "Unconjugated hyperbilirubinemia can be caused by hemolysis or what type of disease, where the liver fails to uptake or conjugate the bilirubin?",
            "options": ["Kidney disease", "Lung disease", "Liver disease", "Heart disease"],
            "answer": "Liver disease"
        },
        {
            "question": "Conjugated bilirubin is termed \"direct\" because it reacts directly with the diazo reagent of which reaction?",
            "options": ["Benedict's reaction", "Van den Bergh reaction", "Biuret reaction", "Sahli's reaction"],
            "answer": "Van den Bergh reaction"
        },
        {
            "question": "Which type of hyperbilirubinemia is typically seen in cases of obstruction in the biliary system?",
            "options": ["Unconjugated hyperbilirubinemia", "Conjugated hyperbilirubinemia", "Hemolytic hyperbilirubinemia", "Hepatic hyperbilirubinemia"],
            "answer": "Conjugated hyperbilirubinemia"
        },
        {
            "question": "The Hematocrit (Hct) of a blood sample is the ratio of the volume of erythrocytes to that of the:",
            "options": ["Plasma", "White blood cells", "Whole blood", "Buffy coat"],
            "answer": "Whole blood"
        },
        {
            "question": "Normal hematocrit values for adult males are typically in the range of:",
            "options": ["36-46%", "40-54%", "Up to 60%", "30-40%"],
            "answer": "40-54%"
        },
        {
            "question": "An elevated hematocrit can be a sign of dehydration (hypovolemia) or what condition where the bone marrow produces excessive numbers of RBCs?",
            "options": ["Anemia", "Hemorrhage", "Polycythemia vera", "Chronic kidney disease"],
            "answer": "Polycythemia vera"
        },
        {
            "question": "A hematocrit of less than what percentage can result in cardiac failure?",
            "options": ["25%", "20%", "15%", "10%"],
            "answer": "15%"
        },
        {
            "question": "For a normal RBC count and hemoglobin amount, the hemoglobin level should be approximately what fraction of the hematocrit level?",
            "options": ["1/2", "1/3", "1/4", "1/5"],
            "answer": "1/3"
        },
        {
            "question": "In the Microhematocrit determination, after centrifugation, the layer resting just above the Red Blood Cells is the:",
            "options": ["Plasma", "Buffy coat (WBCs and PLTs)", "Saline solution", "Drabkin's reagent"],
            "answer": "Buffy coat (WBCs and PLTs)"
        },
        {
            "question": "The Wintrobe method is a macromethod of hematocrit determination that uses what anticoagulant (not specified as an additive, but the method uses a specific preparation)?",
            "options": ["Heparin", "EDTA", "Double Oxalate", "Sodium Citrate"],
            "answer": "Double Oxalate"
        },
        {
            "question": "In the Wintrobe method, the tube is typically centrifuged for how long at 3,500 rpm?",
            "options": ["5 minutes", "10 minutes", "20 minutes", "30 minutes"],
            "answer": "30 minutes"
        },
        {
            "question": "The Haden's Modification, Van Allen's Method, and Sanford Magath Method for hematocrit determination all use variations of what chemical?",
            "options": ["Sodium Heparin", "Sodium Oxalate/Sodium Citrate", "EDTA", "Fluoride"],
            "answer": "Sodium Oxalate/Sodium Citrate"
        },
        {
            "question": "What is the normal Erythrocyte Sedimentation Rate (ESR) for adult males?",
            "options": ["0-20 mm/hr", "0-15 mm/hr", "0-10 mm/hr", "20-30 mm/hr"],
            "answer": "0-10 mm/hr"
        },
        {
            "question": "The mechanism of ESR is determined by the interaction between factors that promote sedimentation (fibrinogen) and factors that resist sedimentation, such as:",
            "options": ["The positive charge of RBCs", "The negative charge of RBCs", "The presence of platelets", "The volume of plasma"],
            "answer": "The negative charge of RBCs"
        },
        {
            "question": "The Black Top blood collection tube is used for which test?",
            "options": ["Coagulation assays", "Plasma glucose determination", "Erythrocyte Sedimentation Rate (ESR)", "Complete Blood Count (CBC)"],
            "answer": "Erythrocyte Sedimentation Rate (ESR)"
        },
        {
            "question": "Which of the following conditions is most likely to cause a decreased hematocrit?",
            "options": ["Polycythemia vera", "Dehydration", "Hemorrhage", "High altitude"],
            "answer": "Hemorrhage"
        },
        {
            "question": "Normal Red Blood Cells settle slowly in the ESR test because they generally do not form:",
            "options": ["Agglutination", "Rouleaux", "Spherocytes", "Target cells"],
            "answer": "Rouleaux"
        },
        {
            "question": "What is a technical error that can result in an increased hematocrit reading?",
            "options": ["Chronic kidney disease", "Malnutrition", "Strenuous exercise", "Inadequate iron uptake"],
            "answer": "Strenuous exercise"
        },
        {
            "question": "The Osmotic Fragility Test is a measure of the RBC's resistance to hemolysis when exposed to a series of increasingly dilute solutions of:",
            "options": ["Glucose", "Potassium chloride", "Saline (Sodium chloride)", "Heparin"],
            "answer": "Saline (Sodium chloride)"
        },
        {
            "question": "The primary factor affecting the osmotic fragility test is the:",
            "options": ["Age of the patient", "Shape of the red cell", "Total white blood cell count", "Hemoglobin concentration"],
            "answer": "Shape of the red cell"
        },
        {
            "question": "An Increased Surface-To-Volume Ratio in a red cell makes it more resistant to hemolysis, resulting in:",
            "options": ["Increased fragility", "Decreased fragility", "Normal fragility", "Hemolysis at 0.85% saline"],
            "answer": "Decreased fragility"
        },
        {
            "question": "Which type of cell, often found in Iron-deficiency anemia and Thalassemia, has the largest surface area for its size and therefore shows decreased osmotic fragility?",
            "options": ["Spherocyte", "Sickle cell", "Target cell", "Elliptocyte"],
            "answer": "Target cell"
        },
        {
            "question": "The spherocyte has the smallest surface area for its volume, which causes it to rupture the most quickly, resulting in:",
            "options": ["Decreased fragility", "Increased fragility", "Normal fragility", "Fragility equal to a target cell"],
            "answer": "Increased fragility"
        },
        {
            "question": "In the Osmotic Fragility Test procedure, the supernatant in the test tube representing 100% hemolysis is typically used to set what on the spectrophotometer?",
            "options": ["The standard curve", "The blank (0% hemolysis)", "The maximum absorbance reading", "The wavelength"],
            "answer": "The maximum absorbance reading"
        },
        {
            "question": "The Osmotic Fragility Test procedure requires the blood to be anticoagulated with what to avoid adding more salts to the blood sample?",
            "options": ["EDTA", "Oxalate", "Citrate", "Heparin"],
            "answer": "Heparin"
        },
        {
            "question": "The Green Top blood collection tube contains which anticoagulant, primarily used for plasma determinations in clinical chemistry and cytogenetic studies?",
            "options": ["EDTA", "Citrate", "Sodium or Lithium Heparin", "Oxalate"],
            "answer": "Sodium or Lithium Heparin"
        },
        {
            "question": "The Light Blue Top blood collection tube contains which anticoagulant and is used for coagulation assays?",
            "options": ["Heparin", "Citrate", "EDTA", "Fluoride"],
            "answer": "Citrate"
        },
        {
            "question": "The Grey Top blood collection tube contains Oxalate as an anticoagulant and which other substance that prevents the enzymes in the blood from working (glycolysis)?",
            "options": ["Citrate", "Heparin", "Fluoride", "EDTA"],
            "answer": "Fluoride"
        },
        {
            "question": "Why is it important that the Light Blue Top tube is full when collecting blood for coagulation assays?",
            "options": ["To prevent the blood from clotting too quickly.", "Because the liquid citrate dilutes the blood, so the dilution must be properly accounted for.", "To prevent air bubbles.", "To ensure the specimen is sterile."],
            "answer": "Because the liquid citrate dilutes the blood, so the dilution must be properly accounted for."
        },
        {
            "question": "Which hematology test is the Black Top tube specifically used for?",
            "options": ["Coagulation assays", "Plasma glucose determination", "Erythrocyte Sedimentation Rate (ESR)", "Osmotic Fragility"],
            "answer": "Erythrocyte Sedimentation Rate (ESR)"
        },
        {
            "question": "The purpose of the Osmotic Fragility Test is to measure the red cells' ability to take up fluid without:",
            "options": ["Changing shape", "Lysing", "Clotting", "Sedimenting"],
            "answer": "Lysing"
        },
        {
            "question": "What is the recommended range for the pH of the blood-saline mixture in the Osmotic Fragility Test?",
            "options": ["6.8", "7.0", "7.4", "7.8"],
            "answer": "7.4"
        },
        {
            "question": "The absorbance of the supernatant in the Osmotic Fragility Test is read on a spectrophotometer at what wavelength?",
            "options": ["450 nm", "500 nm", "540 nm", "600 nm"],
            "answer": "540 nm"
        },
        {
            "question": "The general term for the formation of blood or blood cells in the living body is:",
            "options": ["Hemolysis", "Hemostasis", "Hematogenesis (Hematopoiesis)", "Hemochromatosis"],
            "answer": "Hematogenesis (Hematopoiesis)"
        },
        {
            "question": "Hematopoiesis occurring outside the bone marrow, such as in the spleen, liver, and lymph nodes, is called:",
            "options": ["Myelopoiesis", "Extramedullary hematopoiesis", "Lymphopoiesis", "Erythropoiesis"],
            "answer": "Extramedullary hematopoiesis"
        },
        {
            "question": "A cancer of the blood cells, generally referring to cancers of the white blood cells (WBCs), is known as:",
            "options": ["Anemia", "Thrombocytopenia", "Leukemia", "Polycythemia"],
            "answer": "Leukemia"
        },
        {
            "question": "In a manual differential count, how many white cells are counted and identified?",
            "options": ["Fifty", "One hundred", "Two hundred", "One thousand"],
            "answer": "One hundred"
        },
        {
            "question": "The color of cytoplasm, the presence and color of granules, and what other feature are used to identify cells in a differential count?",
            "options": ["Cell size", "Nuclear-to-cytoplasmic ratio", "Shape and appearance of the nucleus", "Overall cell count"],
            "answer": "Shape and appearance of the nucleus"
        },
        {
            "question": "The Wintrobe method of hematocrit determination uses what volume of blood and tube length?",
            "options": ["0.5 mL, 70 mm", "1.0 mL, 100 mm", "2.0 mL, 110 mm", "5.0 mL, 120 mm"],
            "answer": "2.0 mL, 110 mm"
        },
        {
            "question": "In microhematocrit method, a small volume of blood is drawn into a capillary tube and sealed, then centrifuged for approximately:",
            "options": ["1 minute", "3 minutes", "5 minutes", "10 minutes"],
            "answer": "5 minutes"
        },
        {
            "question": "In the ESR test, the formation of rouleaux, or coin-like stacking of RBCs, is promoted by an increase in which plasma protein?",
            "options": ["Albumin", "Fibrinogen", "Globulin", "Transferrin"],
            "answer": "Fibrinogen"
        },
        {
            "question": "An abnormally low ESR is typically seen in which conditions?",
            "options": ["Anemia", "Multiple Myeloma", "Polycythemia", "Pregnancy"],
            "answer": "Polycythemia"
        },
        {
            "question": "The process where the iron storage protein ferritin releases iron for hemoglobin synthesis is regulated by the liver-derived peptide:",
            "options": ["Thrombin", "Hepcidin", "Angiotensin", "Insulin"],
            "answer": "Hepcidin"
        },
        {
            "question": "In the process of hemoglobin breakdown, the globin chains are degraded into:",
            "options": ["Fatty acids", "Amino acids", "Glucose", "Nucleic acids"],
            "answer": "Amino acids"
        },
        {
            "question": "What is the primary site of erythropoiesis in the fetus during the second trimester of gestation?",
            "options": ["Yolk sac", "Spleen", "Bone marrow", "Liver"],
            "answer": "Liver"
        },
        {
            "question": "The maximum velocity of the ESR test occurs during which phase?",
            "options": ["Lag Phase", "Decantation Phase", "Packing Phase", "Settling Phase"],
            "answer": "Settling Phase"
        },
        {
            "question": "A technical error where the ESR tube is tilted would result in a falsely:",
            "options": ["Decreased ESR", "Increased ESR", "Normal ESR", "No reading"],
            "answer": "Increased ESR"
        },
        {
            "question": "The blood collection tube containing EDTA is identified by which color stopper?",
            "options": ["Red", "Lavender (or Purple)", "Green", "Gray"],
            "answer": "Lavender (or Purple)"
        },
        {
            "question": "The anticoagulant EDTA works by binding to which element, preventing the coagulation cascade?",
            "options": ["Sodium", "Potassium", "Calcium", "Magnesium"],
            "answer": "Calcium"
        },
        {
            "question": "The blood collection tube containing no anticoagulant and primarily used for serum chemistry tests is the:",
            "options": ["Red Top", "Light Blue Top", "Green Top", "Gray Top"],
            "answer": "Red Top"
        },
        {
            "question": "The term for smaller-than-normal red blood cells is:",
            "options": ["Macrocytes", "Microcytes", "Anisocytes", "Poikilocytes"],
            "answer": "Microcytes"
        },
    ],
    
    # --- NEW TOPIC: HEMA PRELIM LABORATORY (100 Questions) ---
    "Hematology Prelim Laboratory": [
        {
            "question": "Hematocrit is a test performed based on the principle of separating the cellular elements of blood from the:",
            "options": ["Buffy coat", "Liquid part, which is plasma", "Sedimentation medium", "Anticoagulant"],
            "answer": "Liquid part, which is plasma"
        },
        {
            "question": "Hematocrit is also commonly known by what acronym?",
            "options": ["RBC", "ESR", "Hb", "PCV (Packed Cell Volume)"],
            "answer": "PCV (Packed Cell Volume)"
        },
        {
            "question": "Hematocrit is defined as the percentage of the packed cell volume (PCV) to the total amount of:",
            "options": ["Plasma", "Cellular elements", "Buffy coat", "Whole blood"],
            "answer": "Whole blood"
        },
        {
            "question": "When correlated with other information like total RBC count and hemoglobin concentration, hematocrit provides useful information about the size and content of:",
            "options": ["Platelets", "White Blood Cells", "Red Blood Cells", "Plasma proteins"],
            "answer": "Red Blood Cells"
        },
        {
            "question": "Hematocrit is essential because the numbers generated by the true tests enable us to calculate the so-called:",
            "options": ["Absolute cell counts", "Differential counts", "RBC indices", "Reticulocyte counts"],
            "answer": "RBC indices"
        },
        {
            "question": "The general calculation formula for Hematocrit is ($Hct (\\%) = \\frac{PRBC \\text{ height}}{Total blood \\text{ height}} \\times 100$). In this formula, PRBC stands for:",
            "options": ["Peripheral Red Blood Cells", "Packed Red Blood Cells", "Platelet Rich Blood Cells", "Plasma Retained Blood Cells"],
            "answer": "Packed Red Blood Cells"
        },
        {
            "question": "In a calculation example where the PRBC height is 42 units and the Total blood height is 95 units, the resulting Hct percentage is approximately:",
            "options": ["42%", "44%", "48%", "40%"],
            "answer": "44%"
        },
        {
            "question": "If a blood column is measured to have a total height of 100 units, and the Hct reading is 44.2 units, the resulting percentage is:",
            "options": ["42.2%", "44.2%", "46.2%", "48.2%"],
            "answer": "44.2%"
        },
        {
            "question": "The layer that forms immediately above the packed red blood cell column after centrifugation is called the:",
            "options": ["Plasma layer", "Buffy coat", "Sediment layer", "Wintrobe layer"],
            "answer": "Buffy coat"
        },
        {
            "question": "Which layer contains White Blood Cells and Platelets?",
            "options": ["Plasma", "Buffy coat", "Packed Red Blood Cells", "Total blood column"],
            "answer": "Buffy coat"
        },
        {
            "question": "The layer that constitutes the supernatant liquid portion above the Buffy coat is the:",
            "options": ["Serum", "Plasma", "Cellular sediment", "Anticoagulant fluid"],
            "answer": "Plasma"
        },
        {
            "question": "The components found in the plasma layer typically include water, hormones, glucose, and:",
            "options": ["Hemoglobin", "Proteins", "Platelets", "Packed RBCs"],
            "answer": "Proteins"
        },
        {
            "question": "In the microhematocrit method, if capillary blood is used, the tube should be:",
            "options": ["Coated with anticoagulant", "Coated with EDTA", "Heparinized", "Non-heparinized"],
            "answer": "Heparinized"
        },
        {
            "question": "If anticoagulated venous blood is used for the microhematocrit method, the capillary tube should:",
            "options": ["Be heparinized", "Not be coated with anticoagulant", "Be filled with NaCl solution", "Contain EDTA"],
            "answer": "Not be coated with anticoagulant"
        },
        {
            "question": "A decrease in Hematocrit typically suggests:",
            "options": ["Polycythemia", "Anemia", "Dehydration", "Increased RBC size"],
            "answer": "Anemia"
        },
        {
            "question": "An increase in Hematocrit typically suggests:",
            "options": ["Anemia", "Overhydration", "Dehydration or Polycythemia", "Decreased RBC production"],
            "answer": "Dehydration or Polycythemia"
        },
        {
            "question": "What characteristic of RBC is not directly determined by Hct but is calculated using Hct and other values?",
            "options": ["Volume", "Percentage", "Mean Cell Volume (MCV)", "Total cell count"],
            "answer": "Mean Cell Volume (MCV)"
        },
        {
            "question": "Why is the Hct determination considered an ideal test to follow the prognosis of anemic patients or bleeding patients?",
            "options": ["It is cheap.", "It requires only 2-3 drops of blood.", "It is time-consuming.", "It measures total Hb concentration."],
            "answer": "It requires only 2-3 drops of blood."
        },
        {
            "question": "What is the approximate length of the special glass capillary tube used in the Microhematocrit method?",
            "options": ["3 cm", "7 cm", "10 cm", "12 cm"],
            "answer": "7 cm"
        },
        {
            "question": "What is the approximate diameter of the special glass capillary tube used in the Microhematocrit method?",
            "options": ["0.5 mm", "1 mm", "2 mm", "3 mm"],
            "answer": "1 mm"
        },
        {
            "question": "The Macrohematocrit method is known as the:",
            "options": ["Sanford Method", "Wintrobe Method", "Westergren Method", "Micro Method"],
            "answer": "Wintrobe Method"
        },
        {
            "question": "Which specialized tube is used in the Macrohematocrit method?",
            "options": ["Capillary tube", "ESR tube", "Wintrobe tube", "Pasteur pipet"],
            "answer": "Wintrobe tube"
        },
        {
            "question": "The Wintrobe tube is characterized as being:",
            "options": ["Small diameter", "Thin-walled", "Short length", "Thick-walled"],
            "answer": "Thick-walled"
        },
        {
            "question": "What instrument is used to fill the Wintrobe tube with the blood sample?",
            "options": ["Automated syringe", "Transfer pipet", "Graduated cylinder", "Long-tipped Pasteur pipet"],
            "answer": "Long-tipped Pasteur pipet"
        },
        {
            "question": "A major disadvantage of the Wintrobe Method, making it \"seldom used,\" is that it is:",
            "options": ["Inaccurate", "Time consuming", "Requires too little blood", "Cannot be used for ESR"],
            "answer": "Time consuming"
        },
        {
            "question": "In the Wintrobe tube, the Hct reading scale typically runs from 0 to 100. Where is the 0 mark located?",
            "options": ["At the bottom", "At the top", "In the middle", "It has two 0 marks"],
            "answer": "At the top"
        },
        {
            "question": "The Wintrobe tube, unlike the micro tube, is typically graduated in units to represent:",
            "options": ["Millimeters", "Percentage (0 to 100)", "g/dL", "cm/hr"],
            "answer": "Percentage (0 to 100)"
        },
        {
            "question": "Why must a long-tipped Pasteur pipet be used to fill the Wintrobe tube?",
            "options": ["To measure the volume precisely.", "To prevent air bubbles from forming.", "To mix the sample thoroughly.", "To ensure the tube is fully sealed."],
            "answer": "To prevent air bubbles from forming."
        },
        {
            "question": "Assuming the Wintrobe tube measures a total height of 100 units, if the Hct is 40, what height does the packed RBC column occupy?",
            "options": ["60 units", "40 units", "33 units", "100 units"],
            "answer": "40 units"
        },
        {
            "question": "The liquid portion above the packed RBCs in the Wintrobe tube primarily represents the plasma, which is roughly what percentage of the total blood volume in a normal person?",
            "options": ["30%", "40%", "50%-60%", "70%-80%"],
            "answer": "50%-60%"
        },
        {
            "question": "If the Hct reading in a Wintrobe tube is 55 and the Hb concentration is 12 g/dL, this indicates a disproportionate relationship, which might suggest:",
            "options": ["Normal RBCs", "RBC clumping", "Microcytic or hypochromic RBCs", "Macrocytic RBCs"],
            "answer": "Microcytic or hypochromic RBCs"
        },
        {
            "question": "The Wintrobe tube is marked with two scales: the left scale is for reading the Hct (0 at the top), and the right scale is typically for reading the:",
            "options": ["Plasma protein concentration", "RBC count", "ESR (Erythrocyte Sedimentation Rate)", "WBC count"],
            "answer": "ESR (Erythrocyte Sedimentation Rate)"
        },
        {
            "question": "When performing the ESR using the Wintrobe method, the tube is generally allowed to stand undisturbed for how long?",
            "options": ["5 minutes", "15 minutes", "60 minutes (1 hour)", "24 hours"],
            "answer": "60 minutes (1 hour)"
        },
        {
            "question": "After centrifugation for Hct determination, what unit is typically used to report the Hct value?",
            "options": ["Fraction", "Percentage (%)", "g/dL", "Units/L"],
            "answer": "Percentage (%)"
        },
        {
            "question": "If the Wintrobe tube is not centrifuged for the adequate time or speed, how would the Hct reading likely be affected?",
            "options": ["It would be falsely decreased.", "It would be falsely increased.", "It would be unaffected.", "It would be exactly 50%."],
            "answer": "It would be falsely increased."
        },
        {
            "question": "The Wintrobe method requires a relatively larger volume of venous blood compared to the Microhematocrit method. What is the typical Wintrobe tube capacity?",
            "options": ["0.5 mL", "1.0 mL", "1.5 mL", "2.0 mL"],
            "answer": "1.0 mL"
        },
        {
            "question": "The major advantage of the Wintrobe method over the Microhematocrit is the ability to also perform the ESR in the same tube. Which part of the tube reading is essential for accurate ESR?",
            "options": ["The Hct reading", "The 0 mark being at the top", "The thickness of the glass", "The volume of the plasma"],
            "answer": "The 0 mark being at the top"
        },
        {
            "question": "The space remaining above the buffy coat and below the 0 mark in the Wintrobe tube is the:",
            "options": ["PRBC", "WBC", "Plasma", "Total Blood"],
            "answer": "Plasma"
        },
        {
            "question": "If the Hct is 35% in a Wintrobe tube (total height 100 units) and the buffy coat is 2 units high, what is the height of the plasma?",
            "options": ["35 units", "2 units", "63 units (100 - 35 - 2)", "65 units"],
            "answer": "63 units (100 - 35 - 2)"
        },
        {
            "question": "Which of the following conditions would make the plasma layer appear dark yellow/orange in the Wintrobe tube?",
            "options": ["Severe anemia", "Jaundice (high bilirubin)", "High white cell count", "Polycythemia"],
            "answer": "Jaundice (high bilirubin)"
        },
        {
            "question": "The Wintrobe tube is marked with increments that typically go down from 0 to 10 for the Hct scale, and up from 0 to 10 for the ESR scale. This double marking is an important feature of the Wintrobe tube. The increment is typically in:",
            "options": ["0.01 units", "0.1 units", "1.0 units", "2.0 units"],
            "answer": "0.1 units"
        },
        {
            "question": "If the sample is Hemolyzed (broken RBCs), how would this affect the Wintrobe Hct reading?",
            "options": ["Falsely increased", "Falsely decreased", "Unaffected", "Always 50%"],
            "answer": "Falsely decreased"
        },
        {
            "question": "If the Wintrobe tube is filled beyond the 100 mark, how would this affect the final percentage calculation for Hct?",
            "options": ["Falsely decreased (as the denominator is higher than 100)", "Falsely increased", "Unaffected", "Makes the test invalid"],
            "answer": "Falsely decreased (as the denominator is higher than 100)"
        },
        {
            "question": "The Microhematocrit method is advantageous because it requires only a small amount of blood, typically:",
            "options": ["1 drop", "2-3 drops", "5 mL", "10 mL"],
            "answer": "2-3 drops"
        },
        {
            "question": "The Microhematocrit method is ideal for following the prognosis of anemic patients or bleeding patients due to its minimal requirement for:",
            "options": ["Time", "Equipment", "Blood volume", "Anticoagulant"],
            "answer": "Blood volume"
        },
        {
            "question": "The specialized glass tube used in the Microhematocrit method is called a:",
            "options": ["Wintrobe tube", "ESR tube", "Capillary tube", "Micropipet"],
            "answer": "Capillary tube"
        },
        {
            "question": "If capillary blood (finger prick) is used, what specific type of capillary tube must be utilized?",
            "options": ["Plain (non-anticoagulated)", "Heparinized (red-tip)", "EDTA-coated", "Citrate-coated"],
            "answer": "Heparinized (red-tip)"
        },
        {
            "question": "If anticoagulated venous blood is used, which type of capillary tube is typically preferred?",
            "options": ["Plain (non-anticoagulated/blue-tip)", "Heparinized", "EDTA-coated", "Citrate-coated"],
            "answer": "Plain (non-anticoagulated/blue-tip)"
        },
        {
            "question": "After filling, the capillary tube is sealed at one end using:",
            "options": ["Parafilm", "A small stopper", "Superglue", "Clay sealant or heat"],
            "answer": "Clay sealant or heat"
        },
        {
            "question": "The filled and sealed capillary tubes are placed in a special centrifuge known as a:",
            "options": ["Microscope centrifuge", "Wintrobe centrifuge", "Microhematocrit centrifuge", "Desktop centrifuge"],
            "answer": "Microhematocrit centrifuge"
        },
        {
            "question": "Why is the centrifugation speed for Microhematocrit much higher (around 10,000-15,000 rpm) than that for Wintrobe (around 3,500 rpm)?",
            "options": ["To keep the cells alive.", "To counteract the surface tension/friction in the small bore tube and achieve maximum packing.", "To reduce the time needed.", "To prevent hemolysis."],
            "answer": "To counteract the surface tension/friction in the small bore tube and achieve maximum packing."
        },
        {
            "question": "If the capillary tube is insufficiently sealed, what technical error will likely occur during centrifugation?",
            "options": ["Plasma loss and falsely high Hct", "Blood loss and contamination", "Falsely low Hct", "Hemolysis"],
            "answer": "Plasma loss and falsely high Hct"
        },
        {
            "question": "The Microhematocrit reader, a circular device, is used to measure the Hct by aligning the bottom of the RBC column with the 0 mark and the top of the plasma with the:",
            "options": ["44.2% mark", "100% mark", "Buffy coat", "ESR mark"],
            "answer": "100% mark"
        },
        {
            "question": "When reading the Microhematocrit, the final reading should be taken at the junction of the packed RBCs and the:",
            "options": ["Plasma", "RBC bottom", "Buffy coat", "Clay sealant"],
            "answer": "Buffy coat"
        },
        {
            "question": "If the Microhematocrit capillary tube is spun for insufficient time, resulting in incomplete packing of RBCs, the reported Hct value would be:",
            "options": ["Falsely decreased", "Falsely increased", "Unaffected", "Zero"],
            "answer": "Falsely increased"
        },
        {
            "question": "A hematocrit determination method that is quick, requires little blood, and is an ideal test for monitoring patient status is the:",
            "options": ["Wintrobe method", "Microhematocrit method", "Sanford method", "ESR method"],
            "answer": "Microhematocrit method"
        },
        {
            "question": "In the Microhematocrit method, the calculated Hct is 45%. If the total blood column height is 70 mm, what is the height of the PRBC column?",
            "options": ["28.5 mm", "31.5 mm (70 \\times 0.45)", "35.0 mm", "45.0 mm"],
            "answer": "31.5 mm (70 \\times 0.45)"
        },
        {
            "question": "Which of the following factors would cause a falsely low Microhematocrit reading?",
            "options": ["Insufficient centrifugation", "Reading above the buffy coat", "Excessive anticoagulant in the venous blood sample", "Not sealing the tube properly"],
            "answer": "Excessive anticoagulant in the venous blood sample"
        },
        {
            "question": "If a Microhematocrit sample is centrifuged correctly, the average thickness of the buffy coat is usually less than:",
            "options": ["1 mm", "2 mm", "5 mm", "10 mm"],
            "answer": "1 mm"
        },
        {
            "question": "For the Microhematocrit method, the capillary tube is often filled by capillary action. It should be filled to approximately what fraction of its length?",
            "options": ["1/4", "1/2", "2/3 to 3/4", "Fully to the top"],
            "answer": "2/3 to 3/4"
        },
        {
            "question": "If the Hct is 42%, the RBC count is $5.0 \\times 10^{6}/\\mu L$, and the Hb is 14 g/dL, which RBC index is most directly calculated using Hct and RBC count?",
            "options": ["MCH", "MCHC", "MCV (Mean Cell Volume)", "ESR"],
            "answer": "MCV (Mean Cell Volume)"
        },
        {
            "question": "In the Microhematocrit method, if the tube is subjected to a prolonged high centrifugation speed, the packing of the RBCs is considered maximum and the value is highly accurate for:",
            "options": ["Anemic patients", "Healthy individuals", "Calculating RBC indices", "Diagnosing polycythemia"],
            "answer": "Calculating RBC indices"
        },
        {
            "question": "The Microhematocrit method is preferred over the Wintrobe method mainly because it is less:",
            "options": ["Accurate", "Expensive", "Time-consuming", "Susceptible to errors"],
            "answer": "Time-consuming"
        },
        {
            "question": "The Erythrocyte Osmotic Fragility Test (EOFT) is based on the principle of the RBC's resistance to hemolysis when placed in solutions of decreasing:",
            "options": ["Glucose concentration", "pH", "Sodium Chloride (NaCl) concentration", "Temperature"],
            "answer": "Sodium Chloride (NaCl) concentration"
        },
        {
            "question": "The main purpose of the EOFT is to measure the RBC's ability to resist hemolysis when exposed to hypotonic environments, which is primarily dependent on the RBC's:",
            "options": ["Hemoglobin type", "Age", "Surface-to-volume ratio", "Anticoagulant used"],
            "answer": "Surface-to-volume ratio"
        },
        {
            "question": "When RBCs are placed in an isotonic solution of NaCl, which is referred to as physiologic saline, what concentration of NaCl is used?",
            "options": ["0.50 %", "0.65 %", "0.85 %", "1.00 %"],
            "answer": "0.85 %"
        },
        {
            "question": "No lysis of normal RBCs will occur when placed in the normal plasma environment because it has an osmotic equivalent of:",
            "options": ["0.50 % NaCl", "0.75 % NaCl", "0.85 % NaCl", "1.00 % NaCl"],
            "answer": "0.85 % NaCl"
        },
        {
            "question": "Normal RBCs typically begin to hemolyze at a NaCl concentration of:",
            "options": ["0.85 %", "0.50 %", "0.65 %", "0.75 %"],
            "answer": "0.50 %"
        },
        {
            "question": "The point at which the first sign of hemolysis (first pink tinge) is observed is known as the:",
            "options": ["Complete Hemolysis (CH)", "Initial Hemolysis (IH)", "Lysis Point", "Fragility Start"],
            "answer": "Initial Hemolysis (IH)"
        },
        {
            "question": "The tube having no sediment of cells in the Sanford method marks the end of the test, known as the:",
            "options": ["Initial Hemolysis (IH)", "Fragility End", "Complete Hemolysis (CH)", "Lysis Stop"],
            "answer": "Complete Hemolysis (CH)"
        },
        {
            "question": "Increased RBC fragility is associated with conditions where the RBCs are less able to swell, such as hereditary spherocytic anemia and hemolytic jaundice. In the Sanford method, Complete Hemolysis is seen in tube:",
            "options": ["Tube 16", "Tube 19", "Tube 20", "Tube 24"],
            "answer": "Tube 20"
        },
        {
            "question": "Decreased osmotic fragility is associated with conditions where RBCs are relatively flat (increased Surface-to-Volume ratio), such as thalassemia and iron deficiency anemia. Initial Hemolysis for this condition is often seen in tube:",
            "options": ["Tube 16", "Tube 19", "Tube 20", "Tube 24"],
            "answer": "Tube 19"
        },
        {
            "question": "For a sample showing increased fragility, the Initial Hemolysis (IH) in the Sanford method is seen in tube 24, and Complete Hemolysis (CH) is seen in tube 20. What is the NaCl% for the Initial Hemolysis in this case?",
            "options": ["0.50 %", "0.48 %", "0.40 % (20 \\times 0.02)", "0.38 %"],
            "answer": "0.48 %"
        },
        {
            "question": "For a sample showing decreased fragility, the Initial Hemolysis (IH) is seen in tube 19, and Complete Hemolysis (CH) is seen in tube 16. What is the NaCl% for the Complete Hemolysis in this case?",
            "options": ["0.38 %", "0.36 % (18 \\times 0.02)", "0.32 % (16 \\times 0.02)", "0.30 %"],
            "answer": "0.32 % (16 \\times 0.02)"
        },
        {
            "question": "Why do RBCs with decreased osmotic fragility (e.g., Target cells in thalassemia) resist lysis in more dilute NaCl solutions?",
            "options": ["They have less Hb.", "They are smaller.", "They have excess membrane surface area, allowing more swelling.", "They are older cells."],
            "answer": "They have excess membrane surface area, allowing more swelling."
        },
        {
            "question": "Hereditary Spherocytic Anemia, characterized by spherical cells, causes RBCs to have:",
            "options": ["Decreased fragility", "Increased fragility", "Normal fragility", "Fragility only in isotonic solution"],
            "answer": "Increased fragility"
        },
        {
            "question": "The blood prepared for the EOFT must be freshly drawn venous blood anticoagulated with:",
            "options": ["EDTA", "Citrate", "Oxalate", "Heparin"],
            "answer": "Heparin"
        },
        {
            "question": "The EOFT is primarily associated with certain types of anemias, particularly those involving abnormal RBC:",
            "options": ["Count", "Hemoglobin", "Membrane and shape", "Production"],
            "answer": "Membrane and shape"
        },
        {
            "question": "Obstructive Jaundice is listed as a condition associated with decreased osmotic fragility. This is likely due to the deposition of what substance in the RBC membrane?",
            "options": ["Bilirubin", "Cholesterol/Lipids", "Iron", "Water"],
            "answer": "Cholesterol/Lipids"
        },
        {
            "question": "Hereditary Ovalocytic Anemia is a condition listed to show increased RBC fragility. The cells in this condition are typically:",
            "options": ["Spherical", "Oval or elliptical", "Sickle-shaped", "Target-shaped"],
            "answer": "Oval or elliptical"
        },
        {
            "question": "When the RBC lyses, the released Hemoglobin turns the supernatant fluid what color?",
            "options": ["Yellow", "Brown", "Clear", "Pink/Red"],
            "answer": "Pink/Red"
        },
        {
            "question": "If the RBCs are already partially hemolyzed before the test begins (e.g., due to improper handling), how would this affect the EOFT results?",
            "options": ["Falsely decreased fragility", "Falsely increased fragility", "No effect", "Invalid results, but not necessarily increased or decreased"],
            "answer": "Falsely increased fragility"
        },
        {
            "question": "What happens to RBCs when they are placed in a hypotonic solution?",
            "options": ["Water moves out, causing crenation.", "Water moves in, causing swelling and eventual lysis.", "Nothing happens; the solution is isotonic.", "The cells immediately shrink."],
            "answer": "Water moves in, causing swelling and eventual lysis."
        },
        {
            "question": "The Sanford Method for EOFT determination uses NaCl solution with an initial concentration of:",
            "options": ["0.85 %", "0.75 %", "0.5 %", "0.4 %"],
            "answer": "0.5 %"
        },
        {
            "question": "In the Sanford Method, how many test tubes are typically used to set up the dilution series?",
            "options": ["10", "12", "14", "25"],
            "answer": "12"
        },
        {
            "question": "The test tubes in the Sanford Method are numbered from 25 down to 14. Which tube is considered the \"control\" or the starting point for the highest NaCl concentration?",
            "options": ["Tube 14", "Tube 25", "Tube 19", "Tube 20"],
            "answer": "Tube 25"
        },
        {
            "question": "In the Sanford Method, the percent salt solution in each tube is obtained by multiplying the test tube number by a constant value of:",
            "options": ["0.01", "0.02", "0.05", "0.10"],
            "answer": "0.02"
        },
        {
            "question": "What is the NaCl% of Test Tube 25 in the Sanford Method?",
            "options": ["0.55 %", "0.50 % (25 \\times 0.02)", "0.45 %", "0.40 %"],
            "answer": "0.50 % (25 \\times 0.02)"
        },
        {
            "question": "What is the NaCl% of Test Tube 14 in the Sanford Method?",
            "options": ["0.30 %", "0.28 %", "0.40 %", "0.32 %"],
            "answer": "0.28 %"
        },
        {
            "question": "The dilution series in the Sanford Method is created by placing 0.5 % NaCl in each tube, then adding varying amounts of what to create the hypotonic conditions?",
            "options": ["Isotonic saline", "Blood", "Distilled water", "Anticoagulant"],
            "answer": "Distilled water"
        },
        {
            "question": "If the Initial Hemolysis (IH) is observed in Test Tube 22, what is the NaCl% at which hemolysis began for that sample?",
            "options": ["0.42 %", "0.40 %", "0.44 % (22 \\times 0.02)", "0.46 %"],
            "answer": "0.44 % (22 \\times 0.02)"
        },
        {
            "question": "If the Complete Hemolysis (CH) is observed in Test Tube 18, what is the NaCl% for that point?",
            "options": ["0.34 %", "0.36 % (18 \\times 0.02)", "0.38 %", "0.40 %"],
            "answer": "0.36 % (18 \\times 0.02)"
        },
        {
            "question": "Which two substances are added to each test tube in the Sanford Method after the initial NaCl and distilled water dilutions are made?",
            "options": ["EDTA and Water", "Heparin and NaCl", "Anticoagulant and Saline", "A drop of blood and water"],
            "answer": "A drop of blood and water"
        },
        {
            "question": "In the Sanford Method, the NaCl% concentration decreases as the tube number:",
            "options": ["Increases", "Decreases", "Stays the same", "Doubles"],
            "answer": "Decreases"
        },
        {
            "question": "Based on the formula and the starting tube 25, the tube number for a concentration of 0.48 % NaCl would be:",
            "options": ["22", "24 (0.48 / 0.02)", "25", "20"],
            "answer": "24 (0.48 / 0.02)"
        },
        {
            "question": "The dilution series in the Sanford method ranges from a maximum NaCl% of 0.50 % down to a minimum theoretical NaCl% (using tube 14) of:",
            "options": ["0.28 %", "0.30 %", "0.28 % (14 \\times 0.02)", "0.14 %"],
            "answer": "0.28 % (14 \\times 0.02)"
        },
        {
            "question": "The Sanford Method is classified as a method of EOFT determination that uses NaCl placed in 12 test tubes, ranging from tube 25 to tube 14. The total number of solutions used (excluding the 0% water control) is:",
            "options": ["10", "12", "14", "25"],
            "answer": "12"
        },
        {
            "question": "If a patient sample showed IH at 0.65 % NaCl, this finding would be:",
            "options": ["Normal", "Decreased Fragility", "Increased Fragility (Hemolysis starting earlier/in higher salt concentration)", "Invalid"],
            "answer": "Increased Fragility (Hemolysis starting earlier/in higher salt concentration)"
        },
        {
            "question": "If the normal Initial Hemolysis is 0.50 % NaCl (Tube 25), a sample that shows Initial Hemolysis in Tube 28 (Hypothetical, 0.56% NaCl) would indicate:",
            "options": ["Normal RBCs", "Decreased Fragility", "Increased Fragility", "Complete Hemolysis"],
            "answer": "Increased Fragility"
        },
        {
            "question": "Obstructive Jaundice is associated with decreased osmotic fragility, meaning the CH (Complete Hemolysis) is observed at a tube number that is:",
            "options": ["Higher than Tube 20", "Lower than Tube 20", "The same as Tube 20", "Exactly Tube 25"],
            "answer": "Lower than Tube 20"
        },
        {
            "question": "If a solution is hypotonic to the RBCs, the osmotic pressure outside the cell is lower than inside, causing:",
            "options": ["Crenation", "No change", "Lysis", "Sedimentation"],
            "answer": "Lysis"
        },
        {
            "question": "The Sanford Method is a visual method where IH is determined by the first pink tinge, and CH by the absence of sediment. What is the limitation of this visual method compared to spectrophotometry?",
            "options": ["It uses too much blood.", "It is less precise and more subjective.", "It is too time-consuming.", "It requires a special centrifuge."],
            "answer": "It is less precise and more subjective."
        },
        {
            "question": "If the NaCl% in a test tube is 0.30 %, what is the corresponding tube number in the Sanford Method?",
            "options": ["14", "15 (0.30 / 0.02)", "16", "17"],
            "answer": "15 (0.30 / 0.02)"
        },
    ]
}

# --- 2. INITIALIZATION AND SETUP ---

# Define the command prefix (what starts a command, e.g., !start)
intents = discord.Intents.default()
# MUST enable message content intent to read user answers
intents.message_content = True

# Use a command prefix (e.g., '!')
bot = commands.Bot(command_prefix='!', intents=intents)

# Dictionary to store the ongoing quiz state for each user
# Stores the correct letter index for the current question
active_quizzes = {}

# --- 3. EVENT: on_ready ---
@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')

# --- 4. COMMAND: !start (REVISED for number selection) ---
@bot.command(name='start')
async def start_quiz(ctx):
    """Starts the quiz by listing available topics with numbers."""
    
    topics_list = list(EXAM_DATA.keys())
    topics_display = "\n".join([f"* **{i+1}.** {topic}" for i, topic in enumerate(topics_list)])

    await ctx.send(
        f"👋 **Hello my love! This bot will help you review for your major subjects. Good luck my baby**\n\n"
        f"**Available Subjects/Topics:**\n{topics_display}\n\n"
        f"**Please type the number (e.g., `1`) or the exact name of the topic you want to review my love.**"
    )
    
    active_quizzes[ctx.author.id] = {"state": "waiting_for_topic"}

# --- 5. COMMAND: !stop (NEW) ---
@bot.command(name='stop')
async def stop_quiz(ctx):
    """Ends the current quiz session for the user."""
    user_id = ctx.author.id
    
    if user_id in active_quizzes and active_quizzes[user_id].get("state") == "in_progress":
        
        final_score = active_quizzes[user_id]["score"]
        current_index = active_quizzes[user_id]["q_index"]
        topic_name = active_quizzes[user_id]["topic"]
        
        await ctx.send(
            f"✋ **Review Session Ended!**\n\n"
            f"You chose to stop the **{topic_name}** review.\n"
            f"You answered **{current_index}** questions and scored **{final_score}/{current_index}** correct answers.\n"
            f"Type `!start` to begin a new session, my love."
        )
        
        del active_quizzes[user_id]
        
    elif user_id in active_quizzes and active_quizzes[user_id].get("state") == "waiting_for_topic":
        await ctx.send(
            f"✋ **Review Session Cancelled.** You didn't select a topic yet.\n"
            f"Type `!start` to try again, my love."
        )
        del active_quizzes[user_id]
        
    else:
        await ctx.send("🧐 You are not currently in an active review session my baby. Type `!start` to begin po")

# --- 6. HELPER FUNCTION: send_question ---
async def send_question(channel, user_id):
    user_quiz = active_quizzes[user_id]
    q_index = user_quiz["q_index"]
    current_q = user_quiz["questions"][q_index]
    
    options_list = []
    correct_answer_index = None # Use None instead of -1
    
    for i, opt in enumerate(current_q["options"]):
        letter = chr(65 + i)
        options_list.append(f"> **{letter}.** {opt}")
        
        if opt == current_q["answer"]:
            correct_answer_index = letter
    
    user_quiz["correct_letter"] = correct_answer_index

    await channel.send(
        f"**Question {q_index + 1}/{len(user_quiz['questions'])}**\n\n"
        f"**{current_q['question']}**\n\n"
        f"**Available Answers (type the letter, e.g., `A`):**\n"
        f"{'\n'.join(options_list)}"
    )

# --- 7. EVENT: on_message (FULLY REVISED) ---
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # --- SAFETY CHECK: Process commands like !stop and skip the rest of the logic ---
    if message.content.startswith(bot.command_prefix):
        await bot.process_commands(message)
        return
    # --------------------------------------------------------------------------------

    user_id = message.author.id
    user_quiz = active_quizzes.get(user_id)
    
    if user_quiz and message.channel == message.channel:
        
        # --- TOPIC SELECTION PHASE (REVISED for number selection) ---
        if user_quiz.get("state") == "waiting_for_topic":
            topic_selection_input = message.content.strip()
            topics_list = list(EXAM_DATA.keys())
            selected_topic = None

            # 1. Try to process input as a number
            try:
                topic_index = int(topic_selection_input) - 1
                if 0 <= topic_index < len(topics_list):
                    selected_topic = topics_list[topic_index]
            except ValueError:
                # 2. If it's not a number, process it as a name (fallback)
                if topic_selection_input in topics_list:
                    selected_topic = topic_selection_input

            if selected_topic:
                topic_questions = EXAM_DATA[selected_topic]
                
                active_quizzes[user_id] = {
                    "topic": selected_topic,
                    "questions": topic_questions,
                    "q_index": 0,
                    "score": 0,
                    "state": "in_progress"
                }
                
                await send_question(message.channel, user_id)
                
            else:
                topics_display = "\n".join([f"* **{i+1}.** {topic}" for i, topic in enumerate(topics_list)])
                await message.channel.send(
                    f"❌ **Invalid Selection, my love.** Please type a valid **topic number** or the exact **topic name** from the list below:\n"
                    f"{topics_display}"
                )
                
        # --- ANSWERING PHASE (REVISED messaging) ---
        elif user_quiz.get("state") == "in_progress":
            
            user_answer_letter = message.content.strip().upper()
            current_q = user_quiz["questions"][user_quiz["q_index"]]
            correct_answer_text = current_q["answer"]
            correct_letter = user_quiz["correct_letter"]

            if user_answer_letter == correct_letter:
                user_quiz["score"] += 1
                prompt = f"✅ **Correct!** Great job, my love. Keep it up."
            else:
                prompt = (
                    f"❌ **Incorrect, my baby.** The correct answer was **{correct_letter}.** (`{correct_answer_text}`)\n"
                    f"We will now proceed to Question {user_quiz['q_index'] + 2} my love. You can do this!"
                )

            await message.channel.send(prompt)

            user_quiz["q_index"] += 1

            if user_quiz["q_index"] < len(user_quiz["questions"]):
                await send_question(message.channel, user_id)
            else:
                total_questions = len(user_quiz["questions"])
                final_score = user_quiz["score"]
                await message.channel.send(
                    f"🎉 **Quiz Complete!** You did great, baby!\n"
                    f"You reviewed the **{user_quiz['topic']}** topic.\n"
                    f"**Final Score:** {final_score}/{total_questions}"
                )
                del active_quizzes[user_id]

# --- 8. RUN THE BOT ---

# Replace the token below with your actual token if you did not set an environment variable.
# For deployment, it's best to use os.environ['DISCORD_TOKEN']
try:
    # Load the token from the DISCORD_TOKEN environment variable
    TOKEN = os.environ.get('DISCORD_TOKEN')
    if TOKEN:
        bot.run(TOKEN)
    else:
        print("FATAL ERROR: DISCORD_TOKEN environment variable is not set. Cannot run bot.")
except Exception as e:
    print(f"An error occurred while running the bot: {e}")