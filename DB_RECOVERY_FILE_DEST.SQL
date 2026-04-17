DROP TABLE DIATIPO.DB_RECOVERY_FILE_DEST CASCADE CONSTRAINTS;

CREATE TABLE DIATIPO.DB_RECOVERY_FILE_DEST
(
  ID           NUMBER(11)                       NOT NULL,
  DB           VARCHAR2(50 BYTE)                NOT NULL,
  NAME         VARCHAR2(20 BYTE)                NOT NULL,
  TOTAL_MB     VARCHAR2(20 BYTE)                NOT NULL,
  USED_MB      VARCHAR2(20 BYTE)                NOT NULL,
  FREE_MB      VARCHAR2(20 BYTE)                NOT NULL,
  PORCENTAGE   VARCHAR2(20 BYTE)                NOT NULL,
  INSERT_TIME  DATE                             NOT NULL
)
TABLESPACE DIATIPO
PCTFREE    10
INITRANS   1
MAXTRANS   255
STORAGE    (
            INITIAL          64K
            NEXT             1M
            MINEXTENTS       1
            MAXEXTENTS       UNLIMITED
            PCTINCREASE      0
            BUFFER_POOL      DEFAULT
           )
LOGGING 
NOCOMPRESS 
NOCACHE;


ALTER TABLE DIATIPO.DB_RECOVERY_FILE_DEST ADD (
  PRIMARY KEY
  (ID)
  USING INDEX
    TABLESPACE DIATIPO
    PCTFREE    10
    INITRANS   2
    MAXTRANS   255
    STORAGE    (
                INITIAL          64K
                NEXT             1M
                MINEXTENTS       1
                MAXEXTENTS       UNLIMITED
                PCTINCREASE      0
                BUFFER_POOL      DEFAULT
               )
  ENABLE VALIDATE);


--  There is no statement for index DIATIPO.SYS_C0013385.
--  The object is created when the parent object is created.

DROP SEQUENCE DIATIPO.DB_RECOVERY_FILE_DEST_SEQ;

CREATE SEQUENCE DIATIPO.DB_RECOVERY_FILE_DEST_SEQ
  START WITH 1
  MAXVALUE 999999999999999999999999999
  MINVALUE 1
  NOCYCLE
  CACHE 20
  NOORDER
  NOKEEP
  NOSCALE
  GLOBAL;


CREATE OR REPLACE TRIGGER DIATIPO.DB_RECOVERY_FILE_DEST_TRG
BEFORE INSERT
ON DIATIPO.DB_RECOVERY_FILE_DEST
REFERENCING NEW AS New OLD AS Old
FOR EACH ROW
BEGIN
-- For Toad:  Highlight column ID
  :new.ID := DB_RECOVERY_FILE_DEST_SEQ.nextval;
END DB_RECOVERY_FILE_DEST_TRG;
/
