DROP TABLE DIATIPO.INDEX_OBJECTS CASCADE CONSTRAINTS;

CREATE TABLE DIATIPO.INDEX_OBJECTS
(
  ID               NUMBER(11)                   NOT NULL,
  DB               VARCHAR2(50 BYTE)            NOT NULL,
  OWNER            VARCHAR2(50 BYTE)            NOT NULL,
  INDEX_NAME       VARCHAR2(50 BYTE)            NOT NULL,
  INDEX_TYPE       VARCHAR2(50 BYTE)            NOT NULL,
  TABLE_NAME       VARCHAR2(50 BYTE)            NOT NULL,
  TABLESPACE_NAME  VARCHAR2(50 BYTE),
  PARTITIONED      VARCHAR2(50 BYTE)            NOT NULL,
  STATUS           VARCHAR2(50 BYTE)            NOT NULL,
  INSERT_TIME      DATE                         NOT NULL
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


ALTER TABLE DIATIPO.INDEX_OBJECTS ADD (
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


--  There is no statement for index DIATIPO.SYS_C0015570.
--  The object is created when the parent object is created.

DROP SEQUENCE DIATIPO.INDEX_OBJECTS_SEQ;

CREATE SEQUENCE DIATIPO.INDEX_OBJECTS_SEQ
  START WITH 1
  MAXVALUE 999999999999999999999999999
  MINVALUE 1
  NOCYCLE
  CACHE 20
  NOORDER
  NOKEEP
  NOSCALE
  GLOBAL;


CREATE OR REPLACE TRIGGER DIATIPO.INDEX_OBJECTS_TRG
BEFORE INSERT
ON DIATIPO.INDEX_OBJECTS
REFERENCING NEW AS New OLD AS Old
FOR EACH ROW
BEGIN
-- For Toad:  Highlight column ID
  :new.ID := INDEX_OBJECTS_SEQ.nextval;
END INDEX_OBJECTS_TRG;
/
