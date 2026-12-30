# 지울 코드와 남길 코드

모양이 비슷해도 판단은 다르다. 이유를 보고 고른다.

## 지운다: 나올 수 없는 값을 검사

정규식이 이미 숫자만 통과시켜서 이 조건은 참이 될 수 없다.

```diff
   const m = s.match(/(\d{1,2})(?::(\d{2}))?-(\d{1,2})(?::(\d{2}))?/);
   if (!m) return undefined;
   const start = toMinutes(Number(m[1]), Number(m[2] ?? 0));
   const end = toMinutes(Number(m[3]), Number(m[4] ?? 0));
-  if (!Number.isFinite(start) || !Number.isFinite(end)) return undefined;
```

## 지운다: 실패를 빈 값으로 숨김

파일이 깨져도 빈 목록으로 보인다. 다음 저장 때 기존 데이터를 덮어써 버린다. 파일이 없는 경우만 빈 목록이고, 깨진 파일은 실패해야 한다.

```diff
   if (!existsSync(file)) return [];
-  try {
-    const parsed = JSON.parse(readFileSync(file, 'utf8'));
-    return Array.isArray(parsed.flyers) ? parsed.flyers : [];
-  } catch {
-    return [];
-  }
+  return SnapshotSchema.parse(JSON.parse(readFileSync(file, 'utf8'))).flyers;
```

## 모은다: 흩어진 입력 검사를 입구 한 곳으로

검사가 필요한 것은 맞지만 함수마다 할 일은 아니다. 요청을 받는 곳에서 한 번 파싱하고, 안에서는 타입을 믿는다.

```diff
-export async function garmentPaths(body: RequestPayload) {
-  if (body.imageIds !== undefined && !Array.isArray(body.imageIds)) {
-    return invalid('의류 목록이 올바르지 않습니다.');
-  }
+const body = GarmentRequest.parse(await request.json());
+
+export async function garmentPaths(body: GarmentRequest) {
```

## 남긴다: 실패해도 되는 이유가 있는 catch

메모리 캐시가 이미 값을 갖고 있어 디스크 저장은 실패해도 된다. 그 이유가 주석에 있다.

```ts
memory.set(key, { expiresAt, value });
try {
  writeFileSync(cacheFile(key), JSON.stringify({ key, expiresAt, value }));
} catch {
  // Disk cache is best-effort; memory cache still applies.
}
```

## 남긴다: 조건을 좁힌 폴백

막혔을 때만 다른 경로로 가고, 나머지 오류는 그대로 던진다.

```ts
function shouldTryProxy(error: unknown): boolean {
  if (!(error instanceof UpstreamError)) return false;
  if (error.status === 403 || error.status === 429 || error.status === 503) return true;
  return error.code === 'NETWORK_ERROR';
}
```

## 바꾼다: 이름이 있는 문제를 직접 구현

이미지를 세 장씩 올리고, 실패하면 다시 시도하고, 화면에 보이는 것부터 올리는 훅이 400줄이다. 실제로는 작업 큐인데 어디에도 그렇게 적혀 있지 않아 전부 읽어야 한다.

```ts
const uploads = new TaskQueue({ concurrency: 3, retries: 3 });

function uploadImage(image: Image) {
  return uploads.add(() => api.upload(image), { priority: image.isVisible ? 1 : 0 });
}
```

줄이면서 빠진 동작이 없는지도 본다. 이 코드는 큐에 넣을 때 순서를 한 번만 정한다. 원래 훅은 보이는 이미지가 바뀌면 순서도 바꿨으므로 그 처리가 더 필요하다. 세 번 모두 실패했을 때 할 일도 호출하는 쪽에 보여야 한다.

(업로드 예시의 출처: [안 봐도 뻔한 우선순위 큐처럼](https://saengmotmi.netlify.app/article/i-dont-read-priority-queues/))
