-- Create project database
CREATE DATABASE IF NOT EXISTS vaccination_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE vaccination_db;

-- Create a dedicated project user (change password)
CREATE USER IF NOT EXISTS 'proj_user'@'localhost' IDENTIFIED BY 'Vinnu@143';
GRANT ALL PRIVILEGES ON vaccination_db.* TO 'proj_user'@'localhost';
FLUSH PRIVILEGES;

USE vaccination_db;

-- Countries (reference)
CREATE TABLE IF NOT EXISTS countries (
  iso3 VARCHAR(3) NOT NULL PRIMARY KEY,
  country_name VARCHAR(120),
  who_region VARCHAR(50)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Vaccines (reference)
CREATE TABLE IF NOT EXISTS vaccines (
  vaccine_code VARCHAR(100) PRIMARY KEY,
  vaccine_description VARCHAR(255)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Coverage table
CREATE TABLE IF NOT EXISTS coverage (
  id INT AUTO_INCREMENT PRIMARY KEY,
  iso3 VARCHAR(3),
  year INT,
  vaccine_code VARCHAR(100),
  target_number BIGINT,
  doses_administered BIGINT,
  coverage_pct DECIMAL(6,2),
  coverage_category VARCHAR(80),
  coverage_category_desc VARCHAR(255),
  FOREIGN KEY (iso3) REFERENCES countries(iso3),
  FOREIGN KEY (vaccine_code) REFERENCES vaccines(vaccine_code),
  INDEX idx_cov_country_year (iso3, year)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Incidence table
CREATE TABLE IF NOT EXISTS incidence (
  id INT AUTO_INCREMENT PRIMARY KEY,
  iso3 VARCHAR(3),
  year INT,
  disease_code VARCHAR(50),
  disease_desc VARCHAR(255),
  denominator VARCHAR(50),
  incidence_rate DECIMAL(12,6),
  FOREIGN KEY (iso3) REFERENCES countries(iso3),
  INDEX idx_inc_country_year (iso3, year)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Reported cases
CREATE TABLE IF NOT EXISTS reported_cases (
  id INT AUTO_INCREMENT PRIMARY KEY,
  iso3 VARCHAR(3),
  year INT,
  disease_code VARCHAR(50),
  disease_desc VARCHAR(255),
  cases_count BIGINT,
  FOREIGN KEY (iso3) REFERENCES countries(iso3),
  INDEX idx_cases_country_year (iso3, year)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Vaccine introduction
CREATE TABLE IF NOT EXISTS vaccine_introduction (
  id INT AUTO_INCREMENT PRIMARY KEY,
  iso3 VARCHAR(3),
  year INT,
  vaccine_desc VARCHAR(255),
  introduced BOOLEAN,
  who_region VARCHAR(50),
  FOREIGN KEY (iso3) REFERENCES countries(iso3)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- Vaccine schedule
CREATE TABLE IF NOT EXISTS vaccine_schedule (
  id INT AUTO_INCREMENT PRIMARY KEY,
  iso3 VARCHAR(3),
  year INT,
  vaccine_code VARCHAR(100),
  schedule_round INT,
  target_pop VARCHAR(80),
  age_administered VARCHAR(80),
  geoarea VARCHAR(80),
  source_comment TEXT,
  FOREIGN KEY (iso3) REFERENCES countries(iso3),
  FOREIGN KEY (vaccine_code) REFERENCES vaccines(vaccine_code)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

