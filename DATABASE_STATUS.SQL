DROP TABLE DIATIPO.DATABASE_STATUS CASCADE CONSTRAINTS;

CREATE TABLE DIATIPO.DATABASE_STATUS
(
  ID               NUMBER(11)                   NOT NULL,
  DB               VARCHAR2(50 BYTE)            NOT NULL,
  INSTANCE_NAME    VARCHAR2(50 BYTE)            NOT NULL,
  HOST_NAME        VARCHAR2(50 BYTE)            NOT NULL,
  PLATFORM_NAME    VARCHAR2(50 BYTE)            NOT NULL,
  CREATED          DATE                         NOT NULL,
  STARTUP          DATE                         NOT NULL,
  UPTIME           VARCHAR2(50 BYTE)            NOT NULL,
  LOG_MODE         VARCHAR2(50 BYTE)            NOT NULL,
  DATABASE_STATUS  VARCHAR2(50 BYTE)            NOT NULL,
  STATUS           VARCHAR2(50 BYTE)            NOT NULL,
  OPEN_MODE        VARCHAR2(50 BYTE)            NOT NULL,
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


ALTER TABLE DIATIPO.DATABASE_STATUS ADD (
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


--  There is no statement for index DIATIPO.SYS_C0013399.
--  The object is created when the parent object is created.

DROP SEQUENCE DIATIPO.DATABASE_STATUS_SEQ;

CREATE SEQUENCE DIATIPO.DATABASE_STATUS_SEQ
  START WITH 1
  MAXVALUE 999999999999999999999999999
  MINVALUE 1
  NOCYCLE
  CACHE 20
  NOORDER
  NOKEEP
  NOSCALE
  GLOBAL;


CREATE OR REPLACE TRIGGER DIATIPO.DATABASE_STATUS_TRG
BEFORE INSERT
ON DIATIPO.DATABASE_STATUS
REFERENCING NEW AS New OLD AS Old
FOR EACH ROW
BEGIN
-- For Toad:  Highlight column ID
  :new.ID := DATABASE_STATUS_SEQ.nextval;
END DATABASE_STATUS_TRG;
/
