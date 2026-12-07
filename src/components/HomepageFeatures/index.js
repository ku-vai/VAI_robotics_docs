import clsx from 'clsx';
import Link from '@docusaurus/Link';
import Heading from '@theme/Heading';
import styles from './styles.module.css';

const FeatureList = [
  {
    to: '/docs/category/ai-worker',
    title: 'AI Worker',
    description: 'FFW-SG2 구동, 양손 VR 조작과 녹화, ACT 학습 및 실기 추론',
  },
  {
    to: '/docs/category/ur5e',
    title: 'UR5e',
    description: 'UR5e와 RG2의 MuJoCo·실기 조작, 시연 녹화, ACT 학습 및 오프라인 추론',
  },
  {
    to: '/docs/pipeline/environment',
    title: 'Pipeline',
    description: '두 로봇이 공유하는 조작 PC 환경과 Jupyter 커널 설정',
  },
];

function Feature({to, title, description}) {
  return (
    <div className={clsx('col col--4', styles.col)}>
      <Link to={to} className={styles.card}>
        <Heading as="h3" className={styles.cardTitle}>
          {title}
        </Heading>
        <p className={styles.cardBody}>{description}</p>
      </Link>
    </div>
  );
}

export default function HomepageFeatures() {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          {FeatureList.map((props, idx) => (
            <Feature key={idx} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}
