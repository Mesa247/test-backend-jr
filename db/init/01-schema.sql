SET NAMES utf8mb4;

CREATE TABLE `Local` (
  `Id` INT NOT NULL,
  `Nombre` VARCHAR(120) NOT NULL,
  `Pais` CHAR(2) NOT NULL,
  `Activo` TINYINT NOT NULL DEFAULT 1,
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `Reserva` (
  `Id` INT NOT NULL AUTO_INCREMENT,
  `LocalId` INT NOT NULL,
  `Fecha` DATETIME NOT NULL,
  `Personas` TINYINT NOT NULL,
  `Estado` TINYINT NOT NULL COMMENT '1=pendiente 2=confirmada 3=cancelada 4=no_show 5=completada',
  `Total` DECIMAL(10,2) NOT NULL DEFAULT 0.00,
  `NombreContacto` VARCHAR(120) NOT NULL,
  `TelefonoContacto` VARCHAR(20) NOT NULL,
  `Creado` DATETIME NOT NULL,
  PRIMARY KEY (`Id`),
  KEY `idx_local_fecha` (`LocalId`, `Fecha`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `Comensal` (
  `Id` INT NOT NULL AUTO_INCREMENT,
  `ReservaId` INT NOT NULL,
  `Nombre` VARCHAR(120) NOT NULL,
  `Email` VARCHAR(160) NOT NULL,
  `Alergias` VARCHAR(255) NULL,
  PRIMARY KEY (`Id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE `ApiToken` (
  `Id` INT NOT NULL,
  `Token` VARCHAR(64) NOT NULL,
  `LocalId` INT NOT NULL,
  `Activo` TINYINT NOT NULL DEFAULT 1,
  PRIMARY KEY (`Id`),
  UNIQUE KEY `uq_token` (`Token`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
