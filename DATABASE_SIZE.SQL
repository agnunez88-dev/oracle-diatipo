DROP TABLE DIATIPO.DATABASE_SIZE CASCADE CONSTRAINTS;

CREATE TABLE DIATIPO.DATABASE_SIZE
(
  ID           NUMBER(11)                       NOT NULL,
  DB           VARCHAR2(50 BYTE)                NOT NULL,
  DBDATE       DATE                             NOT NULL,
  DBSIZE       VARCHAR2(50 BYTE)                NOT NULL,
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


ALTER TABLE DIATIPO.DATABASE_SIZE ADD (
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


--  There is no statement for index DIATIPO.SYS_C0013405.
--  The object is created when the parent object is created.

DROP SEQUENCE DIATIPO.DATABASE_SIZE_SEQ;

CREATE SEQUENCE DIATIPO.DATABASE_SIZE_SEQ
  START WITH 1
  MAXVALUE 999999999999999999999999999
  MINVALUE 1
  NOCYCLE
  CACHE 20
  NOORDER
  NOKEEP
  NOSCALE
  GLOBAL;


CREATE OR REPLACE TRIGGER DIATIPO.DATABASE_SIZE_TRG
BEFORE INSERT
ON DIATIPO.DATABASE_SIZE
REFERENCING NEW AS New OLD AS Old
FOR EACH ROW
BEGIN
-- For Toad:  Highlight column ID
  :new.ID := DATABASE_SIZE_SEQ.nextval;
END DATABASE_SIZE_TRG;
/
