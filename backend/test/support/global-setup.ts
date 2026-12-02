// e2e 전체가 Testcontainers DB 1개를 공유한다(컨테이너 기동·마이그레이션이 느려 스위트마다 띄우지 않음).
// jest --runInBand라 여기서 설정한 process.env가 각 스위트에 그대로 보인다.
import { startKokDb, type KokDb } from './kok-db';

declare global {
  var __KOK_DB__: KokDb | undefined;
}

export default async function globalSetup(): Promise<void> {
  const db = await startKokDb();
  globalThis.__KOK_DB__ = db;
  process.env.DATABASE_URL = db.url('kok_app');
  // 배치 advisory lock은 DIRECT_URL을 쓴다 — 비워 두면 로컬 backend/.env 값(다른 DB)이 새어 들어온다
  process.env.DIRECT_URL = db.url('kok_app');
  process.env.AI_DATABASE_URL = db.url('kok_ai');
  process.env.JWT_SECRET = 'test-jwt-secret';
  process.env.NODE_ENV = 'test';
  // 전역 한도(120/분)는 대량 순회 테스트를 막으므로 끄고, 한도 자체는 IT-15 스위트가 따로 검증한다.
  process.env.THROTTLE_DEFAULT_LIMIT = '100000';
  // 가드가 fail-closed라 e2e 기본은 명시적으로 해제한다(읽기 전용은 IT-13이 켠다).
  process.env.DEMO_ADMIN_READONLY = 'false';
}
