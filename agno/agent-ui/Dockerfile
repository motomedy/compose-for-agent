FROM node

WORKDIR /app

RUN npm install --global corepack@latest
RUN corepack enable pnpm 

COPY package.json pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile
COPY . .
RUN pnpm build

EXPOSE 8340

# Use npm, pnpm doesn't handle exiting gracefully
CMD ["npm", "run", "start", "-p", "8340"]
