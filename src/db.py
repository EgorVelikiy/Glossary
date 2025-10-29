from typing import Dict, Any


STATE_MANAGEMENT_LIBRARY = "State Management Library"
REACT_BUILT_IN = "React Built-in"


glossary_db: Dict[str, Dict[str, Any]] = {
    "redux": {
        "term": "Redux",
        "keyword": "redux",
        "description": (
            "Библиотека для управления состоянием приложения на JavaScript. Redux помогает "
            "разрабатывать приложения, которые ведут себя последовательно, работают в разных "
            "окружениях и легко тестируются."
        ),
        "category": STATE_MANAGEMENT_LIBRARY,
    },
    "mobx": {
        "term": "MobX",
        "keyword": "mobx",
        "description": (
            "Простое, масштабируемое и автономное управление состоянием. MobX использует "
            "реактивное программирование, делая состояние приложения наблюдаемым и автоматически "
            "синхронизируя все производные вычисления."
        ),
        "category": STATE_MANAGEMENT_LIBRARY,
    },
    "zustand": {
        "term": "Zustand",
        "keyword": "zustand",
        "description": (
            "Легковесная и минималистичная библиотека для управления состоянием в React. Zustand "
            "предлагает простой API без избыточного шаблонного кода, характерного для Redux."
        ),
        "category": STATE_MANAGEMENT_LIBRARY,
    },
    "jotai": {
        "term": "Jotai",
        "keyword": "jotai",
        "description": (
            "Библиотека управления состоянием на основе атомарного подхода. В Jotai состояние "
            "разбивается на маленькие атомы, что обеспечивает гранулярный контроль над "
            "ре-рендерингом компонентов."
        ),
        "category": STATE_MANAGEMENT_LIBRARY,
    },
    "recoil": {
        "term": "Recoil",
        "keyword": "recoil",
        "description": (
            "Библиотека управления состоянием от Facebook для React. Recoil предоставляет "
            "атомарный подход к управлению состоянием, который хорошо интегрируется с React "
            "компонентами."
        ),
        "category": STATE_MANAGEMENT_LIBRARY,
    },
    "context-api": {
        "term": "Context API",
        "keyword": "context-api",
        "description": (
            "Встроенный в React механизм для передачи данных через дерево компонентов без необходимости "
            "прокидывать пропсы на каждом уровне. Context API позволяет избежать 'prop drilling' проблемы."
        ),
        "category": REACT_BUILT_IN,
    },
    "use-state": {
        "term": "useState Hook",
        "keyword": "use-state",
        "description": (
            "React Hook для добавления локального состояния в функциональные компоненты. useState "
            "возвращает текущее значение состояния и функцию для его обновления."
        ),
        "category": REACT_BUILT_IN,
    },
    "use-reducer": {
        "term": "useReducer Hook",
        "keyword": "use-reducer",
        "description": (
            "Альтернатива useState для более сложных случаев управления состоянием. useReducer "
            "принимает редьюсер-функцию и начальное состояние, возвращая текущее состояние и метод dispatch."
        ),
        "category": REACT_BUILT_IN,
    },
}


