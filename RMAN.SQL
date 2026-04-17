DROP TABLE DIATIPO.RMAN CASCADE CONSTRAINTS;

CREATE TABLE DIATIPO.RMAN
(
  ID                    NUMBER(11)              NOT NULL,
  DB                    VARCHAR2(50 BYTE)       NOT NULL,
  START_TIME            VARCHAR2(50 BYTE)       NOT NULL,
  END_TIME              VARCHAR2(50 BYTE)       NOT NULL,
  INPUT_TYPE            VARCHAR2(50 BYTE)       NOT NULL,
  OUTPUT_BYTES_DISPLAY  VARCHAR2(50 BYTE)       NOT NULL,
  TIME_TAKEN_DISPLAY    VARCHAR2(50 BYTE)       NOT NULL,
  STATUS                VARCHAR2(50 BYTE)       NOT NULL,
  INSERT_TIME           DATE                    NOT NULL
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


ALTER TABLE DIATIPO.RMAN ADD (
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


--  There is no statement for index DIATIPO.SYS_C0013360.
--  The object is created when the parent object is created.

DROP SEQUENCE DIATIPO.RMAN_SEQ;

CREATE SEQUENCE DIATIPO.RMAN_SEQ
  START WITH 1
  MAXVALUE 999999999999999999999999999
  MINVALUE 1
  NOCYCLE
  CACHE 20
  NOORDER
  NOKEEP
  NOSCALE
  GLOBAL;


CREATE OR REPLACE TRIGGER DIATIPO.RMAN_TRG
BEFORE INSERT
ON DIATIPO.RMAN
REFERENCING NEW AS New OLD AS Old
FOR EACH ROW
BEGIN
-- For Toad:  Highlight column ID
  :new.ID := RMAN_SEQ.nextval;
END RMAN_TRG;
/
